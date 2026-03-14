import pandas as pd

class BatteryScheduler:
    def __init__(self, capacity_kwh=10.0, initial_soc=0.5, max_charge_rate=2.0, max_discharge_rate=2.0):
        self.capacity = capacity_kwh
        self.soc = initial_soc * capacity_kwh  # State of Charge in kWh
        self.max_charge_rate = max_charge_rate
        self.max_discharge_rate = max_discharge_rate

    def calculate_schedule(self, solar_forecast, demand_forecast):
        schedule = []
        current_soc = self.soc
        
        for i in range(min(len(solar_forecast), len(demand_forecast))):
            solar = solar_forecast[i]
            demand = demand_forecast[i]
            net_energy = solar - demand
            
            action = "IDLE"
            energy_change = 0
            
            if net_energy > 0:
                # Excess solar -> Charge battery
                charge_amount = min(net_energy, self.max_charge_rate, self.capacity - current_soc)
                current_soc += charge_amount
                action = "CHARGE"
                energy_change = charge_amount
            elif net_energy < 0:
                # Excess demand -> Discharge battery
                discharge_amount = min(abs(net_energy), self.max_discharge_rate, current_soc)
                current_soc -= discharge_amount
                action = "DISCHARGE"
                energy_change = -discharge_amount
                
            schedule.append({
                "Hour": i,
                "Solar": round(solar, 2),
                "Demand": round(demand, 2),
                "Net": round(net_energy, 2),
                "Action": action,
                "Battery_Level_kWh": round(current_soc, 2),
                "Battery_Percentage": round((current_soc / self.capacity) * 100, 1)
            })
            
        return pd.DataFrame(schedule)

if __name__ == "__main__":
    # Test simulation
    solar_test = [0, 0, 0, 5, 10, 15, 12, 8, 2, 0, 0, 0]
    demand_test = [5, 5, 5, 5, 5, 5, 5, 5, 5, 8, 8, 8]
    
    scheduler = BatteryScheduler()
    plan = scheduler.calculate_schedule(solar_test, demand_test)
    print("Battery Schedule Plan:")
    print(plan)
