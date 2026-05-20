import pandas as pd

class RecommendationEngine:

    def get_recommendations(self, service, input_df):

        recs = []
        row = input_df.iloc[0]

        # -------- GLOBAL RULES --------
        if row.get("cpu_usage", 0) > 85:
            recs.append(("High", "High CPU usage → Check for heavy processes or infinite loops"))

        if row.get("memory_usage", 0) > 85:
            recs.append(("High", "High memory usage → Check memory leaks"))

        if row.get("response_time", 0) > 400:
            recs.append(("Medium", "High response time → Optimize APIs and DB queries"))

        if row.get("error_rate", 0) > 5:
            recs.append(("High", "High error rate → Check logs and exception handling"))

        if row.get("network_latency", 0) > 100:
            recs.append(("Medium", "High latency → Check network/API dependencies"))

        if row.get("disk_usage", 0) > 80:
            recs.append(("Medium", "High disk usage → Clean logs / optimize storage"))

        if row.get("request_count", 0) > 3000:
            recs.append(("Medium", "High traffic → Apply load balancing"))

        # -------- SERVICE-SPECIFIC RULES --------
        service_rules = {
            "payment-service": [
                ("High", "Check payment gateway APIs"),
                ("High", "Validate transaction failures"),
            ],
            "auth-service": [
                ("High", "Check authentication APIs"),
                ("Medium", "Verify token validation"),
            ],
            "inventory-service": [
                ("Medium", "Check stock DB queries"),
                ("Medium", "Validate caching"),
            ],
            "order-service": [
                ("High", "Check order workflow"),
                ("Medium", "Inspect API delays"),
            ],
            "billing-service": [
                ("High", "Check billing calculations"),
                ("Medium", "Validate invoice APIs"),
            ],
            "gateway-service": [
                ("High", "Check API routing"),
            ],
            "search-service": [
                ("Medium", "Optimize search queries"),
            ],
            "recommendation-service": [
                ("Medium", "Check ML model latency"),
            ],
            "shipping-service": [
                ("Medium", "Check logistics APIs"),
            ],
            "fraud-detection-service": [
                ("High", "Check fraud detection rules"),
            ],
            "analytics-service": [
                ("Medium", "Check data pipeline"),
            ],
            "logging-service": [
                ("Low", "Check log rotation"),
            ],
            "monitoring-service": [
                ("Low", "Verify monitoring tools"),
            ],
            "user-service": [
                ("Medium", "Check user DB queries"),
            ],
            "cart-service": [
                ("Medium", "Validate cart APIs"),
            ],
            "email-service": [
                ("Low", "Check email service status"),
            ],
            "sms-service": [
                ("Low", "Check SMS gateway"),
            ],
            "profile-service": [
                ("Low", "Check profile APIs"),
            ],
            "review-service": [
                ("Low", "Validate review DB queries"),
            ],
            "notification-service": [
                ("Low", "Check notification service"),
            ],
        }

        if service in service_rules:
            recs.extend(service_rules[service])

        if not recs:
            recs.append(("Low", "System stable, monitor logs"))

        return recs