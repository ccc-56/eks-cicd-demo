FROM python:3.12-alpine
WORKDIR /app
ARG APP_COMMIT=dev
ENV APP_COMMIT=${APP_COMMIT}
COPY app.py .
EXPOSE 8080
CMD ["python3", "app.py"]
