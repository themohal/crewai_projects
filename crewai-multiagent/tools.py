from crewai.tools import tool
from mcp_client import MCPClient

mcp = MCPClient()


@tool("Weather Alerts Tool")
def weather_alerts(state: str) -> str:
    """
    Get weather alerts for a US state.

    Args:
        state (str): Two-letter US state code like CA, NY

    Returns:
        str: Weather alerts text
    """
    return mcp.get_alerts(state)


@tool("Weather Forecast Tool")
def weather_forecast(lat: float, lon: float) -> str:
    """
    Get weather forecast for a location.

    Args:
        lat (float): Latitude
        lon (float): Longitude

    Returns:
        str: Weather forecast summary
    """
    return mcp.get_forecast(lat, lon)