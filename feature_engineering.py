class FeatureEngineering:

    def transform(self, df):

        # Avoid division by zero
        df["cpu_memory_ratio"] = df["cpu_usage"] / (df["memory_usage"] + 1)

        df["high_cpu"] = (df["cpu_usage"] > 80).astype(int)
        df["high_memory"] = (df["memory_usage"] > 80).astype(int)

        df["latency_per_request"] = df["network_latency"] / (df["request_count"] + 1)

        if "error_rate" in df.columns:
            df["error_load"] = df["error_rate"] * df["request_count"]

        df["total_load"] = df["cpu_usage"] + df["memory_usage"] + df["network_latency"]

        return df