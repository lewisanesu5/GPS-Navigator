#!/usr/bin/env python
"""
🌍 Add New Locations to Navigator System
Easily add new cities and coordinates to the system
"""

import json
from pathlib import Path


# Current cities in the system
CURRENT_CITIES = {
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

LOCATIONS_FILE = Path(__file__).parent / "locations.json"
MAIN_PY = Path(__file__).parent / "main.py"


def print_banner():
    """Print welcome banner."""
    print("\n" + "="*80)
    print("█" + "█"*78 + "█")
    print("█" + "  🌍 ADD NEW LOCATIONS TO NAVIGATOR".center(76) + "█")
    print("█" + "█"*78 + "█")
    print("="*80 + "\n")


def load_locations():
    """Load locations from file or return defaults."""
    if LOCATIONS_FILE.exists():
        with open(LOCATIONS_FILE, 'r') as f:
            return json.load(f)
    return CURRENT_CITIES.copy()


def save_locations(locations):
    """Save locations to JSON file."""
    with open(LOCATIONS_FILE, 'w') as f:
        json.dump(locations, f, indent=2, sort_keys=True)
    print(f"✅ Locations saved to: {LOCATIONS_FILE}")


def show_current():
    """Show current locations."""
    locations = load_locations()
    print("\n📍 Current Locations in System:")
    print("-" * 80)
    print(f"{'City':<20} {'Latitude':<15} {'Longitude':<15} {'Status':<15}")
    print("-" * 80)
    for city, (lat, lon) in sorted(locations.items()):
        status = "✅ Built-in" if city in CURRENT_CITIES else "🆕 Custom"
        print(f"{city:<20} {lat:<15.4f} {lon:<15.4f} {status:<15}")
    print("-" * 80)
    print(f"Total: {len(locations)} locations\n")


def add_single_location():
    """Add a single new location."""
    print("\n🆕 Add New Location")
    print("-" * 80)
    
    locations = load_locations()
    
    while True:
        city = input("Enter city name: ").strip()
        
        if not city:
            print("❌ City name cannot be empty!")
            continue
        
        if city in locations:
            print(f"⚠️  '{city}' already exists!")
            overwrite = input("Overwrite? (y/n): ").strip().lower()
            if overwrite != 'y':
                continue
        
        try:
            lat = float(input("Enter latitude: ").strip())
            lon = float(input("Enter longitude: ").strip())
            
            # Validate coordinates
            if not (-90 <= lat <= 90):
                print("❌ Latitude must be between -90 and 90!")
                continue
            if not (-180 <= lon <= 180):
                print("❌ Longitude must be between -180 and 180!")
                continue
            
            locations[city] = (lat, lon)
            save_locations(locations)
            print(f"✅ Added: {city} ({lat}, {lon})\n")
            
            again = input("Add another location? (y/n): ").strip().lower()
            if again != 'y':
                break
        
        except ValueError:
            print("❌ Please enter valid numbers for coordinates!")


def add_batch_locations():
    """Add multiple locations from CSV format."""
    print("\n📋 Batch Add Locations (CSV Format)")
    print("-" * 80)
    print("Enter locations in format: City, Latitude, Longitude")
    print("Example: Delhi, 28.6139, 77.2090")
    print("Enter blank line when done.\n")
    
    locations = load_locations()
    added = 0
    
    while True:
        line = input("Enter location: ").strip()
        
        if not line:
            break
        
        try:
            parts = [p.strip() for p in line.split(',')]
            if len(parts) != 3:
                print("❌ Format: City, Latitude, Longitude")
                continue
            
            city, lat, lon = parts
            lat = float(lat)
            lon = float(lon)
            
            if not (-90 <= lat <= 90) or not (-180 <= lon <= 180):
                print("❌ Invalid coordinates (lat: -90 to 90, lon: -180 to 180)")
                continue
            
            locations[city] = (lat, lon)
            print(f"✅ Added: {city}")
            added += 1
        
        except ValueError:
            print("❌ Invalid format! Use: City, Latitude, Longitude")
    
    if added > 0:
        save_locations(locations)
        print(f"\n✅ Added {added} locations successfully!\n")
    else:
        print("\n⚠️  No locations added.\n")


def import_from_file():
    """Import locations from a JSON file."""
    print("\n📂 Import from JSON File")
    print("-" * 80)
    
    file_path = input("Enter JSON file path: ").strip()
    
    try:
        with open(file_path, 'r') as f:
            new_locations = json.load(f)
        
        if not isinstance(new_locations, dict):
            print("❌ JSON must be a dictionary: {\"CityName\": [latitude, longitude]}")
            return
        
        locations = load_locations()
        added = 0
        skipped = 0
        
        for city, coords in new_locations.items():
            if isinstance(coords, (list, tuple)) and len(coords) == 2:
                try:
                    lat, lon = float(coords[0]), float(coords[1])
                    if -90 <= lat <= 90 and -180 <= lon <= 180:
                        locations[city] = (lat, lon)
                        added += 1
                    else:
                        skipped += 1
                except (ValueError, TypeError):
                    skipped += 1
            else:
                skipped += 1
        
        save_locations(locations)
        print(f"✅ Imported {added} locations, skipped {skipped} invalid entries\n")
    
    except FileNotFoundError:
        print(f"❌ File not found: {file_path}\n")
    except json.JSONDecodeError:
        print("❌ Invalid JSON format\n")


def export_to_file():
    """Export current locations to JSON file."""
    print("\n💾 Export Locations")
    print("-" * 80)
    
    locations = load_locations()
    default_file = Path(__file__).parent / "locations_export.json"
    
    file_path = input(f"Enter export path (default: {default_file}): ").strip()
    if not file_path:
        file_path = default_file
    
    try:
        with open(file_path, 'w') as f:
            json.dump(locations, f, indent=2, sort_keys=True)
        print(f"✅ Exported {len(locations)} locations to: {file_path}\n")
    except Exception as e:
        print(f"❌ Error exporting: {e}\n")


def delete_location():
    """Delete a location."""
    print("\n🗑️  Delete Location")
    print("-" * 80)
    
    locations = load_locations()
    show_current()
    
    city = input("Enter city name to delete: ").strip()
    
    if city not in locations:
        print(f"❌ City '{city}' not found!\n")
        return
    
    if city in CURRENT_CITIES:
        print("⚠️  This is a built-in city. Deleting will remove it from custom list.")
    
    confirm = input(f"Delete '{city}'? (y/n): ").strip().lower()
    if confirm == 'y':
        del locations[city]
        save_locations(locations)
        print(f"✅ Deleted: {city}\n")
    else:
        print("❌ Deletion cancelled.\n")


def reset_to_default():
    """Reset to default locations."""
    print("\n🔄 Reset to Default")
    print("-" * 80)
    print("This will reset all custom locations to the original set.")
    
    confirm = input("Continue? (y/n): ").strip().lower()
    if confirm == 'y':
        save_locations(CURRENT_CITIES.copy())
        print("✅ Reset to default locations.\n")
    else:
        print("❌ Reset cancelled.\n")


def generate_example_file():
    """Generate an example import file."""
    example = {
        "Delhi": [28.6139, 77.2090],
        "Kolkata": [22.5726, 88.3639],
        "Ahmedabad": [23.0225, 72.5714],
    }
    
    file_path = Path(__file__).parent / "example_locations.json"
    with open(file_path, 'w') as f:
        json.dump(example, f, indent=2)
    
    print(f"✅ Generated example file: {file_path}\n")


def main():
    """Main menu."""
    print_banner()
    
    while True:
        show_current()
        
        print("\n📋 MENU:")
        print("  1. Add single location")
        print("  2. Add batch locations (CSV)")
        print("  3. Import from JSON file")
        print("  4. Export to JSON file")
        print("  5. Delete location")
        print("  6. Reset to default")
        print("  7. Generate example file")
        print("  8. Exit\n")
        
        choice = input("Enter your choice (1-8): ").strip()
        
        if choice == "1":
            add_single_location()
        elif choice == "2":
            add_batch_locations()
        elif choice == "3":
            import_from_file()
        elif choice == "4":
            export_to_file()
        elif choice == "5":
            delete_location()
        elif choice == "6":
            reset_to_default()
        elif choice == "7":
            generate_example_file()
        elif choice == "8":
            print("\n👋 Goodbye!\n")
            break
        else:
            print("❌ Invalid choice!\n")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n🛑 Cancelled by user.\n")
    except Exception as e:
        print(f"\n❌ Error: {e}\n")
