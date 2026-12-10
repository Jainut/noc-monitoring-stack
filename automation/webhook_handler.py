import json
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer


class AlertWebhookHandler(BaseHTTPRequestHandler):
    def do_POST(self):
        if self.path != "/alert":
            self.send_response(404)
            self.end_headers()
            return

        content_length = int(self.headers.get("Content-Length", 0))
        raw_body = self.rfile.read(content_length)

        try:
            payload = json.loads(raw_body.decode("utf-8"))
        except json.JSONDecodeError:
            self.send_response(400)
            self.end_headers()
            return

        timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")

        for alert in payload.get("alerts", []):
            status = alert.get("status", "unknown").upper()
            labels = alert.get("labels", {})
            annotations = alert.get("annotations", {})

            alert_name = labels.get("alertname", "N/A")
            severity = labels.get("severity", "info").upper()
            instance = labels.get("instance", "N/A")
            summary = annotations.get("summary", "")
            description = annotations.get("description", "")

            print(
                f"\n[{timestamp}] [NOC-INCIDENT] [{status}] [{severity}]\n"
                f"  Alerta:    {alert_name}\n"
                f"  Alvo:      {instance}\n"
                f"  Resumo:    {summary}\n"
                f"  Detalhes:  {description}\n"
                f"{'-' * 60}",
                flush=True,
            )

        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"OK")

    def log_message(self, format, *args):
        return


if __name__ == "__main__":
    server = HTTPServer(("0.0.0.0", 5001), AlertWebhookHandler)
    print("NOC Webhook Listener rodando na porta 5001...", flush=True)
    server.serve_forever()