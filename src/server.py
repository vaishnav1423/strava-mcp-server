import os
from pathlib import Path

from dotenv import load_dotenv
from mcp.server import Server
from mcp.server.stdio import stdio_server

# Load env file
env_path = Path(__file__).parent.parent / ".env"
load_dotenv(env_path)

# Import all tools
from tools.get_athlete_profile import TOOL as get_athlete_profile_tool
from tools.get_athlete_stats import TOOL as get_athlete_stats_tool
from tools.get_activity_details import TOOL as get_activity_details_tool
from tools.get_recent_activities import TOOL as get_recent_activities_tool
from tools.list_athlete_clubs import TOOL as list_athlete_clubs_tool
from tools.list_starred_segments import TOOL as list_starred_segments_tool
from tools.get_segment import TOOL as get_segment_tool
from tools.explore_segments import TOOL as explore_segments_tool
from tools.star_segment import TOOL as star_segment_tool
from tools.get_segment_effort import TOOL as get_segment_effort_tool
from tools.list_segment_efforts import TOOL as list_segment_efforts_tool
from tools.list_athlete_routes import TOOL as list_athlete_routes_tool
from tools.get_route import TOOL as get_route_tool
from tools.export_route_gpx import TOOL as export_route_gpx_tool
from tools.export_route_tcx import TOOL as export_route_tcx_tool
from tools.get_activity_streams import TOOL as get_activity_streams_tool
from tools.get_activity_laps import TOOL as get_activity_laps_tool
from tools.get_athlete_zones import TOOL as get_athlete_zones_tool
from tools.get_all_activities import TOOL as get_all_activities_tool


def create_server():
    """Create and configure the MCP server."""
    server = Server("Strava MCP Server")

    tools = [
        get_athlete_profile_tool,
        get_athlete_stats_tool,
        get_activity_details_tool,
        get_recent_activities_tool,
        list_athlete_clubs_tool,
        list_starred_segments_tool,
        get_segment_tool,
        explore_segments_tool,
        star_segment_tool,
        get_segment_effort_tool,
        list_segment_efforts_tool,
        list_athlete_routes_tool,
        get_route_tool,
        export_route_gpx_tool,
        export_route_tcx_tool,
        get_activity_streams_tool,
        get_activity_laps_tool,
        get_athlete_zones_tool,
        get_all_activities_tool,
    ]

    @server.list_tools()
    async def list_tools():
        return tools

    @server.call_tool()
    async def call_tool(name: str, arguments: dict):
        for tool in tools:
            if tool["name"] == name:
                return await tool["execute"](arguments)
        raise ValueError(f"Tool not found: {name}")

    return server


async def main():
    """Start the MCP server."""
    server = create_server()
    async with stdio_server() as transport:
        await server.run(transport, server.create_initialization_options())


if __name__ == "__main__":
    import asyncio

    asyncio.run(main())
