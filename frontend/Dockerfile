# Stage 1: Build frontend
FROM nginx:alpine AS builder

WORKDIR /usr/share/nginx/html

COPY index.html .
COPY style.css .
COPY script.js .

# Stage 2: Production web server
FROM nginx:alpine AS runtime

COPY --from=builder /usr/share/nginx/html /usr/share/nginx/html

# Configure Nginx reverse proxy
COPY nginx.conf /etc/nginx/conf.d/default.conf

EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]
