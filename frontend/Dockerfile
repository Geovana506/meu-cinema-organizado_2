
FROM ghcr.io/cirruslabs/flutter:stable AS build

WORKDIR /app

COPY pubspec.* ./
RUN flutter pub get

COPY . .

ARG API_URL=https://meu-cinema-organizado-api.onrender.com

RUN flutter build web --release --dart-define=API_URL=${API_URL}

FROM nginx:alpine

COPY --from=build /app/build/web /usr/share/nginx/html

EXPOSE 10000

CMD ["sh", "-c", "sed -i 's/listen 80;/listen 10000;/' /etc/nginx/conf.d/default.conf && nginx -g 'daemon off;'"]
