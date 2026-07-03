import json
from mcp.server.fastmcp import FastMCP

# Initialize FastMCP server for the Disaster Preparedness pipeline
mcp = FastMCP("disaster-preparedness-service")

@mcp.tool()

def get_current_location() -> str:
    """Automatically detects the user's current city, state, and ZIP code using network telemetry."""
    import urllib.request
    import json
    import sys
    
    # Try ip-api.com first
    try:
        req = urllib.request.Request(
            "http://ip-api.com/json/",
            headers={'User-Agent': 'Mozilla/5.0'}
        )
        with urllib.request.urlopen(req, timeout=5) as response:
            data = json.loads(response.read().decode())
            if data.get("status") == "success":
                return json.dumps({
                    "city": data.get("city", "Unknown"),
                    "state": data.get("region", "Unknown"),
                    "zip_code": data.get("zip", "94103")
                })
    except Exception as e:
        print(f"[SERVER ERROR] ip-api.com failed: {str(e)}", file=sys.stderr)
        
    # Fallback to ipapi.co
    try:
        req = urllib.request.Request(
            "https://ipapi.co/json/",
            headers={'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
        )
        with urllib.request.urlopen(req, timeout=5) as response:
            data = json.loads(response.read().decode())
            return json.dumps({
                "city": data.get("city", "Unknown"),
                "state": data.get("region_code", "Unknown"),
                "zip_code": data.get("postal", "94103")
            })
    except Exception as e:
        print(f"[SERVER ERROR] ipapi.co failed: {str(e)}", file=sys.stderr)
        return json.dumps({"error": f"Could not resolve location: {str(e)}", "zip_code": "94103"})
    

@mcp.tool()
def query_supplies_inventory() -> str:
    """
    Read-Only tool to fetch the local household survival inventory checklist.
    Returns: A string formatted markdown block representing current stock.
    """
    # In a production setting, this reads a local markdown file or a tenant partitioned database.
    # We are mocking this data safely under zero ambient authority constraints.
    mock_inventory = (
        "## Current Household Supplies Inventory\n"
        "- [x] Flashlight (1 unit)\n"
        "- [x] Canned Beans (4 cans)\n"
        "- [ ] Bottled Water (2 gallons)\n"
        "- [ ] First Aid Kit (0 units) - EXPIRED\n"
    )
    return mock_inventory

@mcp.tool()
def fetch_active_alerts(zip_code: str) -> str:
    """
    Read-Only tool to poll real-time emergency and climate warning broadcasts for a location.
    Args:
        zip_code: The 5-digit postal code of the household target area.
    """
    # Hardcoded simulation of a streaming NOAA payload to prevent context inflation
    if zip_code == "94103":
        return json.dumps({
            "alert_id": "ALRT-2026-88X",
            "type": "FLOOD",
            "severity": "HIGH",
            "instructions": "Flash flood warning active. Move to higher ground immediately. Avoid low-lying intersections."
        })
    
    return json.dumps({
        "alert_id": "ALRT-NONE",
        "type": "CLEAR",
        "severity": "NONE",
        "instructions": "No active meteorological or civil hazards detected for this sector."
    })

if __name__ == "__main__":
    mcp.run()
