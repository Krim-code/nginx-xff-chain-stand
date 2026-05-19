# Nginx X-Forwarded-For Chain Stand

Тестовый стенд для проверки корректного формирования заголовка `X-Forwarded-For`
в цепочке из нескольких nginx reverse proxy.

## Задача

Есть несколько nginx в режиме reverse proxy.  
Запрос пользователя может попасть на любой nginx и пройти через цепочку nginx.

Приложение должно получить:

1. IP пользователя.
2. IP всех nginx, через которые прошёл запрос.
3. Полную цепочку в `X-Forwarded-For`.

При этом приложение не должно получить подложный `X-Forwarded-For`,
который пользователь мог добавить в запрос самостоятельно.

## Состав стенда

- `nginx1` - reverse proxy, порт хоста `8081`
- `nginx2` - reverse proxy, порт хоста `8082`
- `nginx3` - reverse proxy, порт хоста `8083`
- `app` - FastAPI-приложение, выводящее полученный `X-Forwarded-For`

Docker network:

| Service | IP |
|---|---|
| nginx1 | `172.28.0.11` |
| nginx2 | `172.28.0.12` |
| nginx3 | `172.28.0.13` |
| app | `172.28.0.100` |

## Запуск

```bash
docker compose up --build
```

## Проверка контейнеров:

``` 
docker compose ps
```


## Команды для прогона

```bash
docker compose up --build
curl -s http://localhost:8081/direct/ | jq
curl -s http://localhost:8082/direct/ | jq
curl -s http://localhost:8083/direct/ | jq

curl -s http://localhost:8081/chain/nginx1-nginx2/ | jq
curl -s http://localhost:8082/chain/nginx2-nginx3/ | jq
curl -s http://localhost:8081/chain/nginx1-nginx2-nginx3/ | jq

curl -s \
  -H 'X-Forwarded-For: 8.8.8.8, 1.1.1.1, fake-client' \
  http://localhost:8081/chain/nginx1-nginx2-nginx3/ | jq
```