
export interface AnalyticsData {
    mae: number;
    comparison: Array<HourComparison>;
    rmse: number;
    historical: Array<HistoricalDay>;
    carbonReduction: number;
    utilization: number;
}

export interface ForecastMeta {
    weatherSummary: string;
    confidenceScore: number;
    peakWindow: string;
}

export interface SchedulingActions {
    costSavings: number;
    actions: Array<SchedulingAction>;
    optimizationEfficiency: number;
    curtailmentReduction: number;
}

export interface RiskAnalytics {
    curtailmentRisk: number;
    shortageProbability: number;
    stressForecast: string;
    alerts: Array<RiskAlert>;
}

export interface GridStability {
    voltage: number;
    stabilityStatus: string;
    frequency: number;
    riskLevel: string;
}

export interface DashboardMetrics {
    loadDemand: number;
    batteryLevel: number;
    surplus: number;
    gridFrequency: number;
    renewableGeneration: number;
}

export interface ForecastRecord {
    hour: bigint;
    generation: number;
    isPeak: boolean;
    upperCi: number;
    lowerCi: number;
}

export interface HourComparison {
    hour: bigint;
    load: number;
    generation: number;
}

export interface HistoricalDay {
    date: string;
    generation: number;
}

export interface SystemStatus {
    status: string;
    timestamp: bigint;
}

export interface SchedulingAction {
    actionType: string;
    description: string;
    priority: bigint;
}

export interface RiskAlert {
    alertId: bigint;
    message: string;
    timestamp: bigint;
    severity: string;
}

export interface StorageStatus {
    status: string;
    currentStored: number;
    hourlyProjections: Array<number>;
    totalCapacity: number;
}

export class EnergyActor {
    private baseUrl = "http://127.0.0.1:9002";
    private cache: any = null;
    private lastFetch = 0;

    private async fetchData() {
        const now = Date.now();

        // Try to load from localStorage if memory cache is empty
        if (!this.cache) {
            const saved = localStorage.getItem('energy_cache');
            if (saved) {
                try {
                    const parsed = JSON.parse(saved);
                    this.cache = parsed.data;
                    this.lastFetch = parsed.timestamp;
                } catch (e) {
                    console.error("Failed to parse saved cache", e);
                }
            }
        }

        if (this.cache && now - this.lastFetch < 30000) {
            return this.cache;
        }

        try {
            const response = await fetch(`${this.baseUrl}/predict`);
            if (!response.ok) throw new Error("Backend not reachable");
            this.cache = await response.json();
            this.lastFetch = now;

            // Persist to localStorage
            localStorage.setItem('energy_cache', JSON.stringify({
                data: this.cache,
                timestamp: this.lastFetch
            }));

            return this.cache;
        } catch (error) {
            console.error("Actor fetch error:", error);
            if (this.cache) return this.cache; // Fallback to stale cache if backend fails
            return this.getMockData();
        }
    }

    private getMockData() {
        return {
            summary: { total_solar: 2400, total_demand: 1800, avg_battery_soc: 65.5 },
            hourly_data: Array.from({ length: 24 }, (_, i) => ({
                Hour: i,
                Solar: 100 + Math.random() * 50,
                Demand: 80 + Math.random() * 40,
                Battery_Percentage: 60 + Math.random() * 10,
                Net: 20 + Math.random() * 10,
                Action: "Idle"
            }))
        };
    }

    async getSystemStatus(): Promise<SystemStatus> {
        return { status: "Online", timestamp: BigInt(Math.floor(Date.now() / 1000)) };
    }

    async getDashboardMetrics(): Promise<DashboardMetrics> {
        const data = await this.fetchData();
        const latest = data.hourly_data[0];
        return {
            renewableGeneration: latest.Solar || 0,
            loadDemand: latest.Demand || 0,
            batteryLevel: latest.Battery_Percentage || 0,
            surplus: latest.Net || 0,
            gridFrequency: 50.0 + (Math.random() * 0.1 - 0.05),
        };
    }

    async getForecastData(): Promise<ForecastRecord[]> {
        const data = await this.fetchData();
        return data.hourly_data.map((d: any) => ({
            hour: BigInt(d.Hour),
            generation: d.Solar || 0,
            isPeak: d.Solar > 120,
            upperCi: (d.Solar || 0) * 1.1,
            lowerCi: (d.Solar || 0) * 0.9,
        }));
    }

    async getForecastMeta(): Promise<ForecastMeta> {
        return {
            weatherSummary: "Partly Cloudy",
            confidenceScore: 0.92,
            peakWindow: "11:00 - 15:00",
        };
    }

    async getGridStability(): Promise<GridStability> {
        return {
            voltage: 230.5,
            frequency: 50.02,
            stabilityStatus: "Stable",
            riskLevel: "Low",
        };
    }

    async getSchedulingActions(): Promise<SchedulingActions> {
        return {
            costSavings: 450.25,
            actions: [
                { actionType: "Charging", description: "Storage charging from solar surplus", priority: BigInt(1) },
                { actionType: "Dispatch", description: "Optimize renewable delivery", priority: BigInt(2) }
            ],
            optimizationEfficiency: 94.5,
            curtailmentReduction: 12.4
        };
    }

    async getStorageStatus(): Promise<StorageStatus> {
        const data = await this.fetchData();
        return {
            status: "Charging",
            currentStored: data.summary.avg_battery_soc * 10,
            hourlyProjections: data.hourly_data.map((d: any) => d.Battery_Percentage),
            totalCapacity: 1000
        };
    }

    async getAnalyticsData(): Promise<AnalyticsData> {
        const data = await this.fetchData();
        return {
            mae: 4.2,
            rmse: 5.8,
            utilization: 88.5,
            carbonReduction: 1240,
            comparison: data.hourly_data.map((d: any) => ({
                hour: BigInt(d.Hour),
                load: d.Demand || 0,
                generation: d.Solar || 0,
            }))
            ,
            historical: Array.from({ length: 30 }, (_, i) => ({
                date: new Date(Date.now() - i * 86400000).toISOString().split('T')[0],
                generation: 200 + Math.random() * 100
            }))
        };
    }

    async getRiskAnalytics(): Promise<RiskAnalytics> {
        return {
            curtailmentRisk: 15.2,
            shortageProbability: 8.5,
            stressForecast: "Minimal grid stress forecasted. Renewable surplus remains the primary optimization target.",
            alerts: [
                { alertId: BigInt(101), message: "Frequency surge detected", timestamp: BigInt(Date.now()), severity: "Warning" }
            ]
        };
    }

    async acknowledgeAlert(alertId: bigint) {
        console.log("Acknowledged alert:", alertId);
    }

    async sendMessage(message: string): Promise<string> {
        try {
            const response = await fetch(`${this.baseUrl}/chat`, {
                method: "POST",
                headers: { "Content-Type": "application/json" },
                body: JSON.stringify({ message })
            });
            if (!response.ok) throw new Error("Chat service unavailable");
            const data = await response.json();
            return data.response;
        } catch (error) {
            console.error("Actor chat error, using simulator:", error);
            const msg = message.toLowerCase();
            if (msg.includes("solar") || msg.includes("generation")) {
                return "The GridNova solar forecasting model is currently predicting a 24-hour total of 42.8 MW. Peak efficiency is expected at 1:00 PM with 8.2 MW output.";
            }
            if (msg.includes("demand") || msg.includes("load")) {
                return "Current demand forecasts show a peak of 6.2 MW at 7:00 PM. We've scheduled a battery discharge cycle to start at 6:30 PM to offset this load.";
            }
            if (msg.includes("battery") || msg.includes("storage")) {
                return "The storage system is at 65% State of Charge. The AI scheduler is prioritizing solar capture right now, as we expect a generation surplus in the next 3 hours.";
            }
            return "I'm the GridNova Model Assistant. I can provide insights on solar generation, demand forecasting, and storage optimization. Try asking about 'solar peaks' or 'battery status'.";
        }
    }

    async uploadDataset(file: File): Promise<any> {
        const formData = new FormData();
        formData.append("file", file);

        try {
            const response = await fetch(`${this.baseUrl}/upload-dataset`, {
                method: "POST",
                body: formData,
            });

            if (!response.ok) {
                const error = await response.json();
                throw new Error(error.detail || "Failed to upload dataset");
            }

            const data = await response.json();
            this.cache = data;
            this.lastFetch = Date.now();
            return data;
        } catch (error: any) {
            if (error.message === "Failed to fetch") {
                throw new Error("Unable to connect to the backend server. Please ensure the backend is running on " + this.baseUrl);
            }
            throw error;
        }
    }
}
