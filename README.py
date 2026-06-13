# class WasteManagementAgent:
    def __init__(self, threshold=80):
        self.threshold = threshold  # Percentage

    def analyze_bin_status(self, bin_id, fill_level):
        """Processes sensor data and determines action."""
        if fill_level >= self.threshold:
            return {
                "bin_id": bin_id,
                "status": "CRITICAL",
                "action": "Schedule Pickup",
                "fill_level": f"{fill_level}%"
            }
        elif fill_level >= 50:
            return {
                "bin_id": bin_id,
                "status": "WARNING",
                "action": "Monitor",
                "fill_level": f"{fill_level}%"
            }
        else:
            return {
                "bin_id": bin_id,
                "status": "OK",
                "action": "None",
                "fill_level": f"{fill_level}%"
            }

    def optimize_route(self, critical_bins):
        """Placeholder for a TSP (Traveling Salesman Problem) algorithm."""
        print(f"Optimizing collection route for: {critical_bins}")
        # Integration with Google Maps Directions API or OSRM would go here
        return "Route optimized for fuel efficiency."

# Simulation
agent = WasteManagementAgent(threshold=80)
sensor_data = [{"id": "B01", "level": 85}, {"id": "B02", "level": 30}, {"id": "B03", "level": 90}]

critical_list = []
for data in sensor_data:
    report = agent.analyze_bin_status(data['id'], data['level'])
    print(f"Bin {report['bin_id']}: {report['status']} - {report['action']}")
    
    if report['status'] == "CRITICAL":
        critical_list.append(report['bin_id'])

if critical_list:
    print(agent.optimize_route(critical_list))
