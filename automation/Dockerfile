FROM python:3.12-slim
WORKDIR /app
COPY webhook_handler.py .
EXPOSE 5001
CMD ["python", "-u", "webhook_handler.py"]