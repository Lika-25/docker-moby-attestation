# Аналіз архітектури відкритого проєкту Docker (Moby Project)

Атестаційне завдання з дисципліни «Проектування та моделювання ІоТ систем»  
Виконала: студентка групи КНТ-216м, Сімак А. В.  
Перевірила: проф. Табунщик Г. В.

## Посилання
- Досліджуваний проєкт (Moby Project): https://github.com/moby/moby
- Офіційна документація Docker: https://docs.docker.com/get-started/docker-overview/
- Відео-демонстрація (YouTube): https://youtu.be/8EQDNQSmEsg?si=nyf1JreT_feDXEdY

## Вміст репозиторію
- `Звіт індивідуальне завдання Сімак А. КНТ-216м.pdf` — пояснювальна записка.
- `greenbox-demo/` — файли практичної демонстрації (`Dockerfile`, `app.py`).

## Запуск демо
```bash
cd greenbox-demo
docker build -t greenbox-app .
docker run -d --name greenbox -p 8000:8000 -v greenbox_data:/data greenbox-app
```
