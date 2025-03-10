#!/usr/bin/env python3
"""
Route Planner - Main Entry Point
A comprehensive route planning system using OpenStreetMap data and interactive visualization.
"""

import math
import osmnx as ox
import networkx as nx
from geopy.geocoders import Nominatim
import folium
import webbrowser
import argparse
import logging
import sys
from pathlib import Path

from support import codeGenerator
from operation_manager import RouteManager, Route
from utils import Rollouts

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='[%(asctime)s] %(levelname)s: %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger(__name__)

def setup_argparse():
    """Setup command line argument parsing."""
    parser = argparse.ArgumentParser(
        description='Route Planner - Interactive geographic route planning system',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --source "New York, NY" --destination "Boston, MA"
  python main.py --interactive
  python main.py --source "San Francisco" --destination "Los Angeles" --mode walk
        """
    )
    
    parser.add_argument(
        '--source', '-s',
        type=str,
        help='Source location (address or coordinates)'
    )
    
    parser.add_argument(
        '--destination', '-d',
        type=str,
        help='Destination location (address or coordinates)'
    )
    
    parser.add_argument(
        '--mode', '-m',
        type=str,
        default='drive',
        choices=['drive', 'walk', 'bike', 'transit'],
        help='Transportation mode (default: drive)'
    )
    
    parser.add_argument(
        '--optimizer', '-o',
        type=str,
        default='time',
        choices=['time', 'distance'],
        help='Route optimization criteria (default: time)'
    )
    
    parser.add_argument(
        '--interactive', '-i',
        action='store_true',
        help='Run in interactive mode (prompt for source/destination)'
    )
    
    parser.add_argument(
        '--output', '-out',
        type=str,
        default='map.html',
        help='Output HTML file path (default: map.html)'
    )
    
    parser.add_argument(
        '--no-browser', '-nb',
        action='store_true',
        help='Do not automatically open browser after generating map'
    )
    
    parser.add_argument(
        '--verbose', '-v',
        action='store_true',
        help='Enable verbose logging'
    )
    
    return parser

def route_input():
    """Interactive input for route planning."""
    logger.info("Enter route details:")
    starting_point = input('Enter Source: ')
    ending_point = input('Enter Destination: ')
    logger.info(f"Source: {starting_point}")
    logger.info(f"Destination: {ending_point}")
    return [starting_point, ending_point]

def validate_coordinates(coords):
    """Validate coordinate format."""
    try:
        if isinstance(coords, str):
            lat, lng = map(float, coords.split(','))
        else:
            lat, lng = coords
        return -90 <= lat <= 90 and -180 <= lng <= 180
    except (ValueError, TypeError):
        return False

def generate_route(source, destination, mode='drive', optimizer='time', output_file='map.html'):
    """Generate route between source and destination."""
    logger.info(f"Generating route from {source} to {destination}")
    logger.info(f"Mode: {mode}, Optimizer: {optimizer}")
    
    try:
        # Generate coordinates
        logger.info("Converting addresses to coordinates...")
        latlng_codes = codeGenerator(source, destination)
        start_loc_coords = latlng_codes['st_coords']
        end_loc_coords = latlng_codes['ed_coords']
        
        # Validate coordinates
        if not validate_coordinates(start_loc_coords) or not validate_coordinates(end_loc_coords):
            raise ValueError("Invalid coordinates generated")
        
        logger.info(f"Source coordinates: {start_loc_coords}")
        logger.info(f"Destination coordinates: {end_loc_coords}")
        
        # Initialize route manager
        logger.info("Initializing route manager...")
        rm = RouteManager()
        mp = Route()
        rol = Rollouts()
        
        # Get route nodes
        logger.info("Calculating route...")
        map_dict = rm.get_nodes(start_loc_coords, end_loc_coords)
        route_map = mp.generateMap(map_dict)
        
        # Add markers and save
        logger.info("Adding markers and generating map...")
        rs_graph = rol.add_markers(route_map, latlng_codes)
        
        # Save map
        output_path = Path(output_file)
        rs_graph.save(str(output_path))
        logger.info(f"Map saved to: {output_path.absolute()}")
        
        return str(output_path.absolute())
        
    except Exception as e:
        logger.error(f"Error generating route: {str(e)}")
        raise

def main():
    """Main entry point."""
    parser = setup_argparse()
    args = parser.parse_args()
    
    # Set logging level
    if args.verbose:
        logging.getLogger().setLevel(logging.DEBUG)
    
    logger.info("Starting Route Planner...")
    
    # Configure OSMnx
    ox.config(log_console=args.verbose, use_cache=True)
    
    try:
        # Determine source and destination
        if args.interactive:
            source, destination = route_input()
        elif args.source and args.destination:
            source = args.source
            destination = args.destination
        else:
            logger.error("Either provide --source and --destination or use --interactive mode")
            parser.print_help()
            sys.exit(1)
        
        # Generate route
        output_path = generate_route(
            source=source,
            destination=destination,
            mode=args.mode,
            optimizer=args.optimizer,
            output_file=args.output
        )
        
        # Open browser if requested
        if not args.no_browser:
            logger.info("Opening map in browser...")
            webbrowser.open(f'file://{output_path}', new=0)
        
        logger.info("Route planning completed successfully!")
        
    except KeyboardInterrupt:
        logger.info("Operation cancelled by user")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Fatal error: {str(e)}")
        sys.exit(1)

if __name__ == '__main__':
    main()