"""Shortest path demo + live navigator prototype.

Personalized build for Lewis (Engineer).

Run this file directly to:
1. Explore the static Dijkstra demo on a sample road network.
2. Visualize the graph (requires networkx + matplotlib).
3. Fetch real directions and an interactive map via OpenStreetMap's OSRM.

Use ``python all.py --help`` for mode/source/destination options.
"""

from __future__ import annotations

import argparse
import heapq
import os
import json
from pathlib import Path
from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

try:  # Optional graph visualization dependencies
    import matplotlib.pyplot as plt
    import networkx as nx
except ImportError:  # pragma: no cover - optional path
    plt = None
    nx = None

try:  # Optional live-map dependency
    import folium
except ImportError:  # pragma: no cover - optional path
    folium = None

import requests

# --------------------------- Data Structures ---------------------------
Graph = Dict[str, Dict[str, int]]

ORS_ENV_VARS = ("ORS_API_KEY", "OPENROUTESERVICE_API_KEY", "OPENROUTESERVICE_KEY")
ORS_ENV_HINT = ", ".join(ORS_ENV_VARS)
DEFAULT_ORS_API_KEY = "eyJvcmciOiI1YjNjZTM1OTc4NTExMTAwMDFjZjYyNDgiLCJpZCI6IjVkZjJmMjMxNDlhMzRjMTFhOGExMmIwNzE4MTE1YWRjIiwiaCI6Im11cm11cjY0In0="
PERSONALIZED_BANNER = r"""
===============================================
cd C:\Users\Dylan\Desktop\NAVIGATOR
python -m pip install -r requirements.txt
Navigator Console — Engineered by Lewis
Personalized routing demo built for Lewis (Engineer)
===============================================
"""

# Latitude/longitude pairs for live navigation mode (decimal degrees)
DEFAULT_CITY_COORDS: Dict[str, Tuple[float, float]] = {
    "Pune": (18.5204, 73.8567),
    "Mumbai": (19.0760, 72.8777),
    "Nashik": (19.9975, 73.7898),
    "Aurangabad": (19.8762, 75.3433),
    "Nagpur": (21.1458, 79.0882),
    "Indore": (22.7196, 75.8577),
    "Hyderabad": (17.3850, 78.4867),
    "Bengaluru": (12.9716, 77.5946),
    "Chennai": (13.0827, 80.2707),
    "Bhopal": (23.2599, 77.4126),
    "Surat": (21.1702, 72.8311),
    "Jaipur": (26.9124, 75.7873),
}

# Load custom locations if they exist
def load_city_coords() -> Dict[str, Tuple[float, float]]:
    """Load city coordinates from custom file or use defaults."""
    custom_file = Path(__file__).parent / "locations.json"
    if custom_file.exists():
        try:
            with open(custom_file, 'r') as f:
                custom_coords = json.load(f)
                return custom_coords
        except (json.JSONDecodeError, IOError):
            pass
    return DEFAULT_CITY_COORDS.copy()

CITY_COORDS = load_city_coords()


@dataclass
class RouteResult:
    """Container for the numerical result and reconstructed path."""

    distance_km: int
    path: List[str]


@dataclass
class LiveRouteResult:
    """Structured response for real-world directions."""

    distance_km: float
    duration_min: float
    instructions: List[str]
    geometry: List[Tuple[float, float]]  # (lat, lon)
    waypoint_names: List[str]


# --------------------------- Core Algorithm ---------------------------

def build_sample_graph() -> Graph:
    """Return a symmetric adjacency map representing a dozen towns."""

    roads = {
        "Pune": {
            "Mumbai": 150,
            "Nashik": 210,
            "Aurangabad": 250,
            "Hyderabad": 560,
            "Bengaluru": 840,
            "Surat": 420,
        },
        "Mumbai": {
            "Pune": 150,
            "Nashik": 170,
            "Surat": 280,
            "Jaipur": 1140,
            "Chennai": 1330,
        },
        "Nashik": {
            "Pune": 210,
            "Mumbai": 170,
            "Aurangabad": 180,
            "Nagpur": 640,
            "Indore": 460,
            "Surat": 320,
        },
        "Aurangabad": {
            "Pune": 250,
            "Nashik": 180,
            "Nagpur": 470,
            "Indore": 400,
            "Hyderabad": 520,
        },
        "Nagpur": {
            "Aurangabad": 470,
            "Nashik": 640,
            "Indore": 780,
            "Hyderabad": 500,
            "Bhopal": 680,
        },
        "Indore": {
            "Nashik": 460,
            "Aurangabad": 400,
            "Nagpur": 780,
            "Bhopal": 190,
            "Jaipur": 620,
        },
        "Hyderabad": {
            "Pune": 560,
            "Aurangabad": 520,
            "Nagpur": 500,
            "Bengaluru": 570,
            "Chennai": 630,
        },
        "Bengaluru": {
            "Pune": 840,
            "Hyderabad": 570,
            "Chennai": 350,
        },
        "Chennai": {
            "Hyderabad": 630,
            "Bengaluru": 350,
            "Mumbai": 1330,
        },
        "Bhopal": {
            "Nagpur": 680,
            "Indore": 190,
            "Jaipur": 600,
        },
        "Surat": {
            "Pune": 420,
            "Mumbai": 280,
            "Nashik": 320,
            "Jaipur": 920,
        },
        "Jaipur": {
            "Mumbai": 1140,
            "Indore": 620,
            "Bhopal": 600,
            "Surat": 920,
        },
    }
    return roads


def dijkstra(graph: Graph, source: str, destination: str) -> RouteResult:
    """Compute the shortest path using Dijkstra's algorithm."""

    if source not in graph or destination not in graph:
        raise KeyError("Both source and destination must exist in the graph")

    distances: Dict[str, float] = {node: float("inf") for node in graph}
    previous: Dict[str, Optional[str]] = {node: None for node in graph}
    distances[source] = 0

    priority_queue: List[Tuple[float, str]] = [(0, source)]

    while priority_queue:
        current_distance, current_town = heapq.heappop(priority_queue)

        if current_distance > distances[current_town]:
            continue  # Skip outdated queue entries

        if current_town == destination:
            break  # Found the optimal distance to target

        for neighbor, weight in graph[current_town].items():
            candidate_distance = current_distance + weight
            if candidate_distance < distances[neighbor]:
                distances[neighbor] = candidate_distance
                previous[neighbor] = current_town
                heapq.heappush(priority_queue, (candidate_distance, neighbor))

    if distances[destination] == float("inf"):
        raise ValueError(f"No path between {source} and {destination}")

    path = _reconstruct_path(previous, destination)
    return RouteResult(distance_km=int(distances[destination]), path=path)


def _reconstruct_path(previous: Dict[str, Optional[str]], destination: str) -> List[str]:
    """Walk backwards from destination to build the ordered path."""

    path: List[str] = []
    current: Optional[str] = destination
    while current is not None:
        path.append(current)
        current = previous[current]
    path.reverse()
    return path


def _get_city_coords(town: str) -> Tuple[float, float]:
    """Return latitude/longitude for supported towns."""

    try:
        return CITY_COORDS[town]
    except KeyError as exc:  # pragma: no cover - simple guard
        raise KeyError(
            f"{town} is not in CITY_COORDS. Add coordinates to enable live navigation."
        ) from exc


def _resolve_ors_api_key(ors_api_key: Optional[str]) -> Optional[str]:
    if ors_api_key:
        return ors_api_key
    for env_var in ORS_ENV_VARS:
        value = os.getenv(env_var)
        if value:
            return value
    return DEFAULT_ORS_API_KEY


def fetch_live_route(
    provider: str,
    source: str,
    destination: str,
    via: Optional[List[str]],
    ors_api_key: Optional[str],
) -> LiveRouteResult:
    """Delegate to OSRM or OpenRouteService depending on provider."""

    provider = provider.lower()
    via = via or []

    if provider == "ors":
        key = _resolve_ors_api_key(ors_api_key)
        if not key:
            raise ValueError(
                "OpenRouteService selected but no API key provided."
                f" Set --ors-key or define one of: {ORS_ENV_HINT}."
            )
        return fetch_live_route_ors(source, destination, via, key)

    return fetch_live_route_osrm(source, destination, via)


def fetch_live_route_ors(
    source: str,
    destination: str,
    via: Optional[List[str]],
    api_key: str,
) -> LiveRouteResult:
    """Call OpenRouteService Directions API with the provided key."""

    via = via or []
    waypoints = [source] + via + [destination]
    coordinates = [_get_city_coords(town) for town in waypoints]
    ors_coords = [[lon, lat] for lat, lon in coordinates]

    payload = {
        "coordinates": ors_coords,
        "instructions": True,
        "geometry": True,
        "geometry_format": "geojson",
    }
    headers = {
        "Authorization": api_key,
        "Content-Type": "application/json",
    }
    url = "https://api.openrouteservice.org/v2/directions/driving-car"
    response = requests.post(url, json=payload, headers=headers, timeout=15)
    response.raise_for_status()
    data = response.json()

    routes = data.get("routes")
    if not routes:
        raise ValueError("OpenRouteService did not return any routes")

    route = routes[0]
    summary = route.get("summary", {})
    geometry_points = route.get("geometry", {}).get("coordinates", [])
    geometry = [(lat, lon) for lon, lat in geometry_points]

    instructions: List[str] = []
    step_number = 1
    for segment in route.get("segments", []):
        for step in segment.get("steps", []):
            instruction_text = step.get("instruction", "Proceed")
            distance_km = step.get("distance", 0.0) / 1000
            instructions.append(f"{step_number:02d}. {instruction_text} ({distance_km:.1f} km)")
            step_number += 1

    return LiveRouteResult(
        distance_km=summary.get("distance", 0.0) / 1000,
        duration_min=summary.get("duration", 0.0) / 60,
        instructions=instructions,
        geometry=geometry,
        waypoint_names=waypoints,
    )


def fetch_live_route_osrm(
    source: str,
    destination: str,
    via: Optional[List[str]] = None,
) -> LiveRouteResult:
    """Call the public OSRM API to retrieve real-world directions."""

    via = via or []
    waypoints = [source] + via + [destination]
    coordinates = [_get_city_coords(town) for town in waypoints]
    osrm_query = ";".join(f"{lon:.6f},{lat:.6f}" for lat, lon in coordinates)
    url = f"https://router.project-osrm.org/route/v1/driving/{osrm_query}"
    params = {
        "overview": "full",
        "geometries": "geojson",
        "steps": "true",
        "annotations": "false",
    }

    response = requests.get(url, params=params, timeout=8)
    response.raise_for_status()
    data = response.json()
    if not data.get("routes"):
        raise ValueError("OSRM did not return any routes")

    route = data["routes"][0]
    geometry = [(lat, lon) for lon, lat in route["geometry"]["coordinates"]]

    instructions: List[str] = []
    step_number = 1
    for leg in route.get("legs", []):
        for step in leg.get("steps", []):
            maneuver = step.get("maneuver", {})
            maneuver_type = maneuver.get("type", "drive")
            road_name = step.get("name") or "unnamed road"
            distance_km = step.get("distance", 0.0) / 1000
            instruction = f"{step_number:02d}. {maneuver_type.title()} via {road_name} ({distance_km:.1f} km)"
            instructions.append(instruction)
            step_number += 1

    return LiveRouteResult(
        distance_km=route["distance"] / 1000,
        duration_min=route["duration"] / 60,
        instructions=instructions,
        geometry=geometry,
        waypoint_names=waypoints,
    )


def list_available_towns(graph: Graph) -> str:
    """Return a comma-separated catalog of towns for display."""

    return ", ".join(sorted(graph))


def prompt_for_locations(graph: Graph) -> Tuple[str, str, List[str]]:
    """Interactively collect a current location and destinations."""

    print("Available towns:")
    print(list_available_towns(graph))
    print()

    current = _prompt_for_town("Enter your current location: ", graph)
    print("Add at least one more town to build your trip (type 'done' to finish).")

    planned: List[str] = []
    while True:
        entry = input("Next town (or 'done'): ").strip()
        if entry.lower() == "done":
            if not planned:
                print("Please add at least one destination before finishing.\n")
                continue
            break
        if entry not in graph:
            print("Unknown town. Please pick one from the list above.")
            continue
        if entry == current:
            print("You're already at that town. Pick a different stop.")
            continue
        planned.append(entry)

    destination = planned[-1]
    via = planned[:-1]
    print(
        f"Trip summary: start at {current}, end at {destination}"
        + (f", via {', '.join(via)}" if via else "")
    )
    return current, destination, via


def _prompt_for_town(message: str, graph: Graph) -> str:
    """Keep asking until the user provides a valid town name."""

    while True:
        town = input(message).strip()
        if town in graph:
            return town
        print("Unknown town. Please try again.")


def _prompt_yes_no(message: str) -> bool:
    """Return True when the user enters yes/y."""

    while True:
        response = input(message).strip().lower()
        if response in {"y", "yes"}:
            return True
        if response in {"n", "no"}:
            return False
        print("Please respond with 'y' or 'n'.")


def save_live_route_map(
    geometry: List[Tuple[float, float]],
    waypoint_names: List[str],
    target_file: Path,
) -> Optional[Path]:
    """Render an interactive HTML map using Folium if available."""

    if folium is None:
        print("Install folium to generate an interactive map (pip install folium).\n")
        return None

    if not geometry:
        print("Skipping map rendering because no geometry was returned.\n")
        return None

    start = geometry[0]
    m = folium.Map(location=start, zoom_start=6, control_scale=True)
    folium.PolyLine(geometry, color="#1f77b4", weight=5, opacity=0.9).add_to(m)

    folium.Marker(
        location=geometry[0],
        popup=f"Start: {waypoint_names[0]}",
        icon=folium.Icon(color="green", icon="play"),
    ).add_to(m)
    folium.Marker(
        location=geometry[-1],
        popup=f"Destination: {waypoint_names[-1]}",
        icon=folium.Icon(color="red", icon="flag-checkered"),
    ).add_to(m)

    if len(waypoint_names) > 2:
        for town in waypoint_names[1:-1]:
            lat, lon = _get_city_coords(town)
            folium.CircleMarker(
                location=(lat, lon),
                radius=5,
                color="#ff7f0e",
                fill=True,
                fill_opacity=0.8,
                popup=f"Waypoint: {town}",
            ).add_to(m)

    target_file.parent.mkdir(parents=True, exist_ok=True)
    m.save(target_file)
    return target_file


# --------------------------- Presentation Layer ---------------------------

def format_path(path: List[str]) -> str:
    """Return an ASCII arrow-separated representation of the path."""

    return " -> ".join(path)


def format_directions(path: List[str]) -> str:
    """Generate step-by-step directions in plain language."""

    if not path:
        return "No directions available."

    instructions: List[str] = []
    for index, town in enumerate(path):
        if index == 0:
            instructions.append(f"Start at {town}")
        elif index == len(path) - 1:
            instructions.append(f"arrive at {town}")
        else:
            instructions.append(f"go to {town}")
    return " -> ".join(instructions)


def maybe_display_directions(path: List[str], prompt_user: bool) -> None:
    """Show directions immediately or only when the user confirms."""

    if not path:
        print("No path available to describe.\n")
        return

    if prompt_user:
        if _prompt_yes_no("View directions from your current location now? (y/n): "):
            print(f"Directions: {format_directions(path)}\n")
        else:
            print()
    else:
        print(f"Directions: {format_directions(path)}\n")


def visualize_route(graph: Graph, path: List[str]) -> None:
    """Draw the full graph and highlight the shortest path if libs available."""

    if nx is None or plt is None:
        print(
            "Visualization skipped (install networkx and matplotlib via requirements.txt).\n"
        )
        return

    G = nx.Graph()
    for town, neighbors in graph.items():
        for neighbor, distance in neighbors.items():
            G.add_edge(town, neighbor, weight=distance)

    pos = nx.spring_layout(G, seed=7)

    plt.figure(figsize=(8, 6))
    nx.draw_networkx_nodes(G, pos, node_size=800, node_color="#cfe2f3")
    nx.draw_networkx_labels(G, pos, font_size=9)
    nx.draw_networkx_edges(G, pos, width=1.5, edge_color="#999999")

    # Highlight the shortest path in red
    path_edges = list(zip(path[:-1], path[1:]))
    nx.draw_networkx_edges(G, pos, edgelist=path_edges, width=2.5, edge_color="#d62728")

    edge_labels = nx.get_edge_attributes(G, "weight")
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, font_size=8)

    plt.title("Lewis' Personalized Road Network — Shortest Route Highlighted")
    plt.suptitle("Designed and engineered by Lewis", fontsize=10, y=0.97)
    plt.axis("off")
    plt.tight_layout()
    plt.show()


def describe_live_navigation_extension() -> None:
    """Print next-step ideas for production-grade navigation."""

    print("Advanced extension ideas:")
    steps = [
        "1. Swap OSRM for Google Directions or Mapbox to include live traffic and toll data.",
        "2. Cache geocoding + routing results locally so repeat queries stay fast.",
        "3. Stream GPS pings from a device and re-run routing when the user deviates from the path.",
        "4. Layer in POI search (fuel, food) and dynamically insert stops.",
        "5. Bundle everything into a Flask/FastAPI backend + React/Folium front-end for full-stack navigation.",
    ]
    for step in steps:
        print(step)
    print(
        "\nTip: store API keys in environment variables, set aggressive timeouts, and add retries"
        " around HTTP calls for reliability.\n"
    )


def run_static_demo(
    graph: Graph, source: str, destination: str, prompt_user: bool
) -> Optional[List[str]]:
    """Execute the original Dijkstra flow with helpful console output."""

    try:
        result = dijkstra(graph, source, destination)
    except KeyError as exc:
        print(f"Static demo error: {exc}\n")
        return None

    print("=== Static Graph Demo ===")
    print(f"Shortest distance from {source} to {destination}: {result.distance_km} km")
    print(f"Ordered path: {format_path(result.path)}")
    maybe_display_directions(result.path, prompt_user)
    return result.path


def run_live_demo(
    source: str,
    destination: str,
    via: Optional[List[str]],
    map_path: Path,
    prompt_user: bool,
    provider: str,
    ors_key: Optional[str],
) -> None:
    """Call OSRM for real distances and emit navigator-style data."""

    print("=== Live OSRM Navigator ===")
    try:
        live_route = fetch_live_route(provider, source, destination, via, ors_key)
    except requests.exceptions.RequestException as exc:
        print(f"Live routing failed due to a network issue: {exc}\n")
        return
    except (KeyError, ValueError) as exc:
        print(f"Live routing failed: {exc}\n")
        return

    summary = (
        f"Distance: {live_route.distance_km:.1f} km | ETA: {live_route.duration_min:.1f} min"
    )
    print(summary)
    print("Waypoints: " + " -> ".join(live_route.waypoint_names))

    should_show = True
    if prompt_user:
        should_show = _prompt_yes_no("Show turn-by-turn directions now? (y/n): ")

    if should_show and live_route.instructions:
        print("Turn-by-turn directions:")
        for instruction in live_route.instructions:
            print(f"  - {instruction}")
    elif should_show:
        print("OSRM returned zero steps (possible API change).")

    saved_map = save_live_route_map(live_route.geometry, live_route.waypoint_names, map_path)
    if saved_map:
        print(f"Interactive map saved to {saved_map.resolve()} (open in a browser).\n")
    else:
        print("Map rendering skipped.\n")


# --------------------------- Driver Code ---------------------------

def parse_args(cli_args: Optional[List[str]] = None) -> argparse.Namespace:
    """Parse CLI switches for selecting demo mode and towns."""

    parser = argparse.ArgumentParser(
        description="Graph-based shortest path demo plus live OSRM navigator",
    )
    parser.add_argument(
        "--mode",
        choices=["static", "live", "both"],
        default="both",
        help="Select which demo(s) to run.",
    )
    parser.add_argument("--source", default="Pune", help="Starting town")
    parser.add_argument("--destination", default="Nagpur", help="Destination town")
    parser.add_argument(
        "--via",
        nargs="*",
        default=[],
        help="Optional intermediate towns for live mode",
    )
    parser.add_argument(
        "--map-file",
        default="live_route_map.html",
        help="Where to save the folium map (live mode)",
    )
    parser.add_argument(
        "--prompt",
        default=True,
        action=argparse.BooleanOptionalAction,
        help="Interactively ask for towns and confirmation prompts.",
    )
    parser.add_argument(
        "--plot",
        default=True,
        action=argparse.BooleanOptionalAction,
        help="Render the static graph visualization (disable for headless runs).",
    )
    parser.add_argument(
        "--provider",
        choices=["osrm", "ors"],
        default="osrm",
        help="Select the live routing backend (OSRM or OpenRouteService).",
    )
    parser.add_argument(
        "--ors-key",
        default=None,
        help=f"OpenRouteService API key (falls back to env vars: {ORS_ENV_HINT}).",
    )
    return parser.parse_args(cli_args)


def main(cli_args: Optional[List[str]] = None) -> None:
    args = parse_args(cli_args)
    graph = build_sample_graph()

    source = args.source
    destination = args.destination
    via = args.via

    if args.prompt:
        source, destination, via = prompt_for_locations(graph)

    static_path: Optional[List[str]] = None
    if args.mode in {"static", "both"}:
        static_path = run_static_demo(graph, source, destination, args.prompt)
        if args.plot and static_path:
            visualize_route(graph, static_path)

    if args.mode in {"live", "both"}:
        run_live_demo(
            source,
            destination,
            via,
            Path(args.map_file),
            args.prompt,
            args.provider,
            args.ors_key,
        )

    describe_live_navigation_extension()


if __name__ == "__main__":
    print(PERSONALIZED_BANNER)
    main()
