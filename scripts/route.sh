#!/bin/bash
# Route Planning Script
# This script provides quick route planning between two locations

echo "Route Planner - Quick Route Generation"
echo "======================================"

# Check if source and destination are provided as arguments
if [ $# -eq 2 ]; then
    SOURCE="$1"
    DESTINATION="$2"
    echo "Source: $SOURCE"
    echo "Destination: $DESTINATION"
    echo ""
    
    # Generate route
    python main.py \
        --source "$SOURCE" \
        --destination "$DESTINATION" \
        --mode drive \
        --optimizer time \
        --output "route_$(date +%Y%m%d_%H%M%S).html"
        
elif [ $# -eq 0 ]; then
    echo "Running in interactive mode..."
    echo "Enter source and destination when prompted."
    echo ""
    
    # Run in interactive mode
    python main.py --interactive
    
else
    echo "Usage: $0 [source destination]"
    echo ""
    echo "Examples:"
    echo "  $0 \"New York, NY\" \"Boston, MA\""
    echo "  $0 \"San Francisco, CA\" \"Los Angeles, CA\""
    echo "  $0  # Run in interactive mode"
    echo ""
    exit 1
fi

echo ""
echo "Route planning completed!" 