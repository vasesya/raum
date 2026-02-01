# Техническое задание: E-Shop "Stylish Eyeglasses Frames"

## 1. Общая информация о проекте

**Название проекта:** Stylish Eyeglasses Frames E-Shop

**Описание:** Разработка полнофункционального веб-приложения для продажи стильных оправ для очков с поддержкой каталога товаров, фильтрации, корзины и оформления заказов с интеграцией платежной системы.

**Язык интерфейса:** English

**Тип интерфейса:** SPA-подобное приложение с использованием HTMX для асинхронных обновлений DOM

---

## 2. Стек технологий

### Backend
- **Framework:** Django 4.2+
- **WSGI Server:** Gunicorn
- **Database:** PostgreSQL 14+
- **ORM:** Django ORM

### Frontend
- **CSS Framework:** Tailwind CSS 3.x
- **Dynamic Interactions:** HTMX 1.9+
- **Reactive Components:** Alpine.js 3.x
- **Template Engine:** Django Templates (Jinja2-compatible)

### DevOps & Infrastructure
- **Containerization:** Docker & Docker Compose
- **Web Server:** Nginx (reverse proxy)
- **Static Files:** WhiteNoise / Nginx static serving
- **Media Storage:** Local storage (可升级至AWS S3/Cloudinary)

### Payment Integration
- **Payment Gateway:** NOWPayments API

### Additional Tools
- **Package Manager:** pip (Python), npm (Node.js)
- **Code Quality:** black, flake8, isort
- **Testing:** pytest, pytest-django
- **Environment Management:** python-dotenv

---

## 3. Функциональные требования

### 3.1 Общие требования

- Все страницы должны быть адаптивными (mobile-first подход)
- Использование HTMX для асинхронных запросов вместо полной перезагрузки страниц
- Поддержка состояния (state management) через Alpine.js для клиентских компонентов
- REST API endpoints для взаимодействия с фронтенда
- Все API endpoints должны возвращать JSON или HTML фрагменты для HTMX

### 3.2 Главная страница (Homepage)

- Привлекательный hero section с призывом к действию
- Отображение популярных/рекомендуемых товаров (до 6 товаров)
- Логотип и брендирование в шапке (header)
- Навигационное меню с ссылкой на каталог
- Кнопка доступа к корзине товаров в header (с индикатором количества товаров)
- Footer с основной информацией

### 3.3 Каталог товаров (Product Catalog)

#### Список товаров
- Отображение товаров в сетке (grid layout, 3-4 колонки на desktop, адаптивное на мобильных)
- Каждая карточка товара содержит:
  - Изображение продукта
  - Название оправы
  - Цену (в USD)
  - Краткое описание
  - Кнопку "View Details" / "Add to Cart"
  - Рейтинг/отзывы (опционально)

#### Фильтрация по категориям
- Sidebar с фильтрами категорий:
  - Классические (Classic)
  - Современные (Modern)
  - Винтаж (Vintage)
  - Спортивные (Sport)
  - Детские (Kids)
- Динамическое обновление списка товаров при выборе категории (HTMX запрос)
- Возможность выбора нескольких категорий одновременно
- Отображение активных фильтров с возможностью их очистки

#### Сортировка
- Опция сортировки: по популярности, цене (возрастание/убывание), новинкам
- HTMX обновление при изменении сортировки

#### Поиск
- Поле поиска в шапке сайта
- Поиск по названию и описанию товара
- Real-time поиск с автодополнением (HTMX)

### 3.4 Детальная страница товара (Product Detail Page)

- Галерея изображений товара (главное фото + дополнительные фото)
- Название, цена, описание товара
- Категория товара
- Характеристики (материал, цвет, размер, вес и т.д.)
- Доступность товара (в наличии / нет)
- Кнопка "Add to Cart" с выбором количества (spinner/input)
- Кнопка "Add to Wishlist" (если реализуется функционал)
- Отзывы и рейтинги товара (опционально)
- Related products (похожие товары) внизу страницы

### 3.5 Корзина товаров (Shopping Cart)

#### Модальное окно корзины
- Визуально выделенное модальное окно (overlay)
- Список товаров в корзине:
  - Изображение товара (thumbnail)
  - Название товара
  - Цена за единицу
  - Количество (с кнопками +/- для изменения)
  - Сумма по товару (цена × количество)
  - Кнопка удаления товара из корзины
- Итоговая сумма товаров
- Налоги (если применимо) - опционально
- Доставка (если применимо) - опционально
- **Финальная сумма к оплате**

#### Функциональность корзины
- Добавление товаров в корзину (с сохранением количества)
- Изменение количества товаров в корзине
- Удаление товаров из корзины
- Очистка всей корзины
- Сохранение корзины в sessionStorage / localStorage (клиент) и базе данных (сервер) для зарегистрированных пользователей
- Обновление корзины через HTMX без полной перезагрузки страницы
- Синхронизация счетчика в header при изменении корзины

### 3.6 Оформление заказа (Checkout)

#### Форма оформления заказа
- Разделение на этапы (steps):
  1. **Информация о доставке (Shipping Information)**
     - Имя и фамилия
     - Email
     - Телефон
     - Адрес
     - Город
     - Почтовый индекс
     - Страна
  
  2. **Метод доставки (Shipping Method)** - опционально
     - Выбор способа доставки
     - Отображение стоимости доставки
  
  3. **Способ оплаты (Payment Method)**
     - Выбор оплаты через NOWPayments
  
  4. **Подтверждение заказа (Order Review)**
     - Итоговый просмотр всех данных заказа
     - Кнопка "Place Order"

#### Валидация
- Клиентская валидация (HTML5 + Alpine.js)
- Серверная валидация (Django validators)
- Визуальное отображение ошибок валидации

#### Обработка заказа
- Создание заказа в базе данных со статусом "Pending"
- Перенаправление на страницу оплаты NOWPayments
- Сохранение информации о заказе и товарах

### 3.7 Платежная система (NOWPayments Integration)

#### Интеграция NOWPayments
- Создание платежного счета через API NOWPayments при оформлении заказа
- Получение payment URL и перенаправление пользователя
- Поддержка криптовалют (BTC, ETH и т.д.) и стейблкоинов (USDT, USDC)
- Webhook для подтверждения платежа:
  - Обновление статуса заказа на "Paid"
  - Отправка уведомления на email

#### Страница успешного платежа
- Отображение информации об успешном заказе
- Номер заказа, дата, сумма
- Информация о доставке
- Список купленных товаров
- Кнопка для скачивания квитанции (опционально)

#### Страница отмены платежа
- Информация об отмене платежа
- Опция повторного оформления заказа
- Восстановление товаров в корзине

### 3.8 Пользовательские аккаунты (User Accounts) - Опционально

- Регистрация пользователя
- Вход/выход из аккаунта
- Профиль пользователя (редактирование данных)
- История заказов
- Сохраненные адреса доставки

### 3.9 Административная панель (Admin Panel)

- Django Admin с кастомизацией для управления:
  - Товарами (создание, редактирование, удаление, загрузка изображений)
  - Категориями
  - Заказами (просмотр, изменение статуса)
  - Пользователями (опционально)

---

## 4. Нефункциональные требования

### 4.1 Безопасность

- **CSRF Protection:** Django CSRF middleware включена на всех POST/PUT/DELETE запросах
- **XSS Protection:** Все пользовательские данные должны быть экранированы в шаблонах Django
- **SQL Injection Prevention:** Использование Django ORM (parameterized queries)
- **Content Security Policy (CSP):** Реализация CSP headers
- **HTTPS:** Поддержка HTTPS в production (настройка Nginx)
- **Environment Variables:** Использование .env файлов для секретов (SECRET_KEY, API ключи, database credentials)
- **API Key Security:** NOWPayments API key и webhook secret хранятся в .env
- **Input Validation:** Валидация всех пользовательских входов на сервере
- **Rate Limiting:** Ограничение количества запросов к API (опционально, для защиты от brute-force)
- **Secure Cookies:** Использование Secure, HttpOnly флагов для cookies
- **Password Hashing:** Использование Django built-in password hashers (если реализуются аккаунты)

### 4.2 Производительность

- **Кэширование:** Использование Redis/memcached для кэширования каталога товаров (опционально)
- **Pagination:** Постраничный вывод товаров (20 товаров на страницу)
- **Image Optimization:** Сжатие и оптимизация изображений товаров (Pillow, использование WebP)
- **Database Indexing:** Индексирование часто используемых полей (category, price, created_at)
- **Lazy Loading:** Ленивая загрузка изображений (loading="lazy" атрибут)
- **Minification:** Минификация CSS и JavaScript в production
- **Gzip Compression:** Включение Gzip compression на Nginx уровне

### 4.3 Масштабируемость

- **Модульная архитектура:** Отделение функционала по Django apps (products, orders, cart, payments)
- **Микросервисная подготовка:** Структура кода должна позволять в будущем выделить платежный сервис отдельно
- **Load Balancing:** Nginx настроена для балансировки нагрузки на несколько экземпляров Gunicorn

### 4.4 Надежность

- **Error Handling:** Graceful error handling с информативными сообщениями об ошибках
- **Logging:** Логирование всех важных событий (покупки, ошибки, платежи)
- **Database Backups:** Периодические backups PostgreSQL (настройка в Docker)
- **Health Checks:** Health check endpoint для мониторинга

### 4.5 Поддерживаемость кода

- **Code Style:** Следование PEP 8 (black, flake8, isort)
- **DRY Principle:** Избегание дублирования кода
- **SOLID Principles:** Применение принципов объектно-ориентированного программирования
- **Documentation:** Docstrings для всех функций и классов
- **Comments:** Понятные комментарии для сложной логики
- **Design Patterns:** Использование паттернов (Factory, Strategy, Repository и т.д.)
- **Unit Tests:** Минимум 80% покрытие тестами критической логики
- **Version Control:** Git с понятными commit messages (conventional commits)

---

## 5. Архитектура приложения

### 5.1 Структура проекта Django

```
eyeglasses-shop/
├── config/                          # Конфиг Django
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── apps/
│   ├── products/                    # Приложение товаров
│   │   ├── models.py                # Product, Category
│   │   ├── views.py                 # ProductListView, ProductDetailView
│   │   ├── serializers.py           # ProductSerializer
│   │   ├── urls.py
│   │   ├── forms.py
│   │   └── templates/
│   ├── cart/                        # Приложение корзины
│   │   ├── models.py                # Cart, CartItem
│   │   ├── views.py                 # CartView, AddToCartView
│   │   ├── services.py              # CartService для бизнес-логики
│   │   ├── urls.py
│   │   └── templates/
│   ├── orders/                      # Приложение заказов
│   │   ├── models.py                # Order, OrderItem
│   │   ├── views.py                 # CheckoutView, OrderConfirmView
│   │   ├── forms.py                 # CheckoutForm
│   │   ├── urls.py
│   │   ├── services.py              # OrderService
│   │   └── templates/
│   ├── payments/                    # Приложение платежей
│   │   ├── models.py                # Payment
│   │   ├── views.py                 # PaymentCallbackView
│   │   ├── services.py              # NOWPaymentsService
│   │   ├── utils.py                 # Webhook verification
│   │   ├── urls.py
│   │   └── templates/
│   └── common/                      # Общие утилиты
│       ├── decorators.py
│       ├── mixins.py
│       ├── exceptions.py
│       └── utils.py
├── static/
│   ├── css/
│   │   └── style.css                # Tailwind CSS (compiled)
│   ├── js/
│   │   ├── alpine-config.js         # Alpine.js конфиг
│   │   └── htmx-config.js           # HTMX конфиг
│   └── images/
├── media/                           # Пользовательские файлы (изображения товаров)
├── templates/
│   ├── base.html                    # Базовый шаблон
│   ├── home.html                    # Главная страница
│   ├── components/                  # Переиспользуемые компоненты HTMX
│   │   ├── cart_modal.html
│   │   ├── product_card.html
│   │   ├── pagination.html
│   │   └── filters.html
│   └── pages/
├── tests/
│   ├── unit/
│   ├── integration/
│   └── fixtures/
├── docker-compose.yml
├── Dockerfile
├── nginx.conf
├── .env.example
├── requirements.txt
├── pytest.ini
├── manage.py
└── README.md
```

### 5.2 Основные модели данных

```python
# Products App
class Category(models.Model):
    name: str
    slug: str
    description: str

class Product(models.Model):
    name: str
    slug: str
    description: str
    price: Decimal
    category: ForeignKey(Category)
    in_stock: bool
    created_at: DateTime
    image: ImageField
    specifications: JSONField  # Material, color, size, etc.

class ProductImage(models.Model):
    product: ForeignKey(Product)
    image: ImageField
    is_primary: bool

# Cart App
class Cart(models.Model):
    user: ForeignKey(User, null=True)
    session_key: str
    created_at: DateTime
    updated_at: DateTime

class CartItem(models.Model):
    cart: ForeignKey(Cart)
    product: ForeignKey(Product)
    quantity: int
    added_at: DateTime

# Orders App
class Order(models.Model):
    order_number: str  # Уникальный номер заказа
    user: ForeignKey(User, null=True)
    email: str
    phone: str
    full_name: str
    address: str
    city: str
    postal_code: str
    country: str
    total_amount: Decimal
    status: str  # CHOICES: pending, paid, processing, shipped, delivered, cancelled
    created_at: DateTime
    updated_at: DateTime

class OrderItem(models.Model):
    order: ForeignKey(Order)
    product: ForeignKey(Product)
    quantity: int
    price: Decimal  # Цена на момент покупки

# Payments App
class Payment(models.Model):
    order: ForeignKey(Order)
    amount: Decimal
    currency: str  # USD, EUR
    payment_id: str  # NOWPayments payment ID
    status: str  # CHOICES: pending, completed, failed, expired
    payment_method: str  # Cryptocurrency type
    created_at: DateTime
    updated_at: DateTime
    webhook_received: bool
```

---

## 6. API Endpoints (REST)

### Products API
- `GET /api/products/` - Список товаров с фильтрацией и сортировкой
- `GET /api/products/<id>/` - Детали товара
- `GET /api/categories/` - Список категорий
- `GET /api/products/search/?q=<query>` - Поиск товаров

### Cart API
- `GET /cart/` - Получить содержимое корзины (HTML для HTMX)
- `POST /cart/add/` - Добавить товар в корзину (AJAX/HTMX)
- `POST /cart/remove/<item_id>/` - Удалить товар из корзины
- `POST /cart/update/<item_id>/` - Обновить количество товара
- `POST /cart/clear/` - Очистить корзину
- `GET /api/cart/count/` - Получить количество товаров в корзине (JSON)

### Orders API
- `GET /checkout/` - Форма оформления заказа
- `POST /checkout/` - Создать заказ
- `GET /order/<order_id>/` - Просмотр заказа
- `GET /order-success/` - Страница успеха после платежа
- `GET /order-cancelled/` - Страница отмены платежа

### Payments API
- `POST /payments/webhook/nowpayments/` - Webhook от NOWPayments (обновление статуса платежа)
- `GET /payments/status/<order_id>/` - Проверка статуса платежа

---

## 7. Frontend архитектура (HTMX + Alpine.js)

### 7.1 HTMX использование

- **Динамическая фильтрация** - `hx-get="/api/products/?category=..."` при выборе категории
- **Поиск в реальном времени** - `hx-trigger="keyup changed delay:300ms"` для search input
- **Добавление в корзину** - `hx-post="/cart/add/"` без перезагрузки страницы
- **Сортировка** - `hx-get="/api/products/?sort=..."` при изменении select
- **Обновление корзины** - `hx-swap="outerHTML"` для обновления модального окна

### 7.2 Alpine.js использование

- **State Management** для корзины (выделение активных фильтров, счетчик товаров)
- **Modal управление** - открытие/закрытие корзины
- **Form validation** - клиентская валидация перед отправкой
- **UI interactions** - spinner при загрузке, hover effects

### 7.3 Компоненты

**Переиспользуемые HTMX компоненты:**
- `product_card.html` - Карточка товара в каталоге
- `cart_modal.html` - Модальное окно корзины
- `filters.html` - Фильтры по категориям
- `pagination.html` - Пагинация
- `product_image_gallery.html` - Галерея изображений

---

## 8. Развертывание (Docker & Nginx)

### 8.1 Docker структура

```
Dockerfile          # Образ для Django приложения
docker-compose.yml  # Оркестрация сервисов:
                    # - web (Django + Gunicorn)
                    # - db (PostgreSQL)
                    # - nginx (Reverse proxy)
                    # - redis (опционально, для кэширования)
```

### 8.2 Nginx конфигурация

- Reverse proxy к Gunicorn
- Статические файлы (CSS, JS, изображения)
- GZIP compression
- Кэширование статических ассетов
- SSL/TLS поддержка

### 8.3 Environment variables

```
DEBUG=False
SECRET_KEY=<secret>
ALLOWED_HOSTS=example.com
DATABASE_URL=postgresql://user:password@db:5432/eyeshop_db
NOWPAYMENTS_API_KEY=<key>
NOWPAYMENTS_API_SECRET=<secret>
NOWPAYMENTS_WEBHOOK_SECRET=<secret>
EMAIL_BACKEND=smtp
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_HOST_USER=<email>
EMAIL_HOST_PASSWORD=<password>
```

---

## 9. Требования к коду

### 9.1 Архитектурные паттерны

- **Service Layer Pattern** - Бизнес-логика в отдельных классах (CartService, OrderService, NOWPaymentsService)
- **Repository Pattern** - Абстракция доступа к данным (опционально, для сложной логики)
- **Mapper Pattern** - Преобразование моделей в DTO для API (serializers)
- **Mixin Pattern** - Переиспользуемая функциональность в view классах

### 9.2 ООП принципы

- **Encapsulation** - Приватные методы для внутренней логики
- **Inheritance** - Базовые view классы (BaseProductView, BaseOrderView)
- **Polymorphism** - Различные типы платежей (интерфейс PaymentGateway)
- **Abstraction** - Абстрактные базовые классы для сервисов

### 9.3 SOLID принципы

- **S**ingle Responsibility - Каждый класс отвечает за одно
- **O**pen/Closed - Открыто для расширения, закрыто для модификации
- **L**iskov Substitution - Замена базовых классов на производные
- **I**nterface Segregation - Узкие интерфейсы
- **D**ependency Inversion - Зависимость от абстракций

### 9.4 Code Quality

- **Black** для форматирования кода
- **isort** для сортировки импортов
- **flake8** для линтинга
- **mypy** для статического анализа типов (опционально)
- **Docstrings** для всех публичных функций и классов (Google style)
- **Comments** для сложной логики (бизнес-правила, алгоритмы)
- **Type hints** для функций (PEP 484)

### 9.5 Testing

```
tests/
├── unit/
│   ├── test_product_models.py
│   ├── test_cart_service.py
│   ├── test_order_service.py
│   └── test_nowpayments_service.py
├── integration/
│   ├── test_checkout_flow.py
│   ├── test_payment_webhook.py
│   └── test_cart_operations.py
└── fixtures/
    ├── products.py
    ├── users.py
    └── orders.py
```

- **Minimal Coverage:** 80% покрытие критической логики
- **TDD подход** для новых функций
- **Mocking** внешних сервисов (NOWPayments API)

---

## 10. Данные для инициализации

### Sample Data

- Минимум 3 категории оправ
- Минимум 12 товаров (по 4 в каждой категории)
- Изображения товаров высокого качества
- Описания товаров на английском языке

### Фикстуры для тестирования

```python
# Пример фикстуры
@pytest.fixture
def product():
    return Product.objects.create(
        name="Classic Black Frames",
        slug="classic-black-frames",
        price=99.99,
        category=category,
        in_stock=True
    )
```

---

## 11. Процессы и сценарии использования

### 11.1 Сценарий 1: Просмотр товаров и фильтрация

1. Пользователь заходит на главную страницу
2. Кликает "Browse Catalog"
3. Видит полный каталог товаров
4. Выбирает категорию "Vintage" → HTMX запрос → обновление списка
5. Сортирует по цене (возрастание) → обновление списка

### 11.2 Сценарий 2: Добавление в корзину и оформление

1. Пользователь кликает на товар → открывается детальная страница
2. Нажимает "Add to Cart" → товар добавляется, уведомление
3. Открывает корзину (modal) → видит добавленный товар
4. Нажимает "Proceed to Checkout" → переход на страницу оформления
5. Заполняет форму с информацией о доставке
6. Нажимает "Place Order" → создается заказ, перенаправление на NOWPayments

### 11.3 Сценарий 3: Оплата заказа

1. Пользователь перенаправлен на NOWPayments payment page
2. Выбирает способ оплаты (например, Bitcoin)
3. Отправляет платеж
4. NOWPayments отправляет webhook с подтверждением
5. Статус заказа обновляется на "Paid"
6. Пользователь перенаправлен на страницу успеха
7. На почту отправляется письмо с подтверждением

---

## 12. Критерии приемки

✅ Каталог товаров с полной фильтрацией работает без перезагрузок страницы (HTMX)
✅ Корзина товаров функциональна (добавление, удаление, изменение количества)
✅ Оформление заказа прошло полный цикл с валидацией
✅ Интеграция NOWPayments работает (создание платежа, обработка webhook)
✅ Код следует лучшим практикам Python/Django (black, flake8, PEP 8)
✅ Реализованы все ООП и SOLID принципы
✅ Тесты покрывают критическую логику (80%+)
✅ Документация по кодовой базе (README, docstrings)
✅ Docker контейнеризация работает без ошибок
✅ Nginx reverse proxy правильно проксирует запросы
✅ Все страницы адаптивны и работают на мобильных устройствах
✅ Безопасность: CSRF, XSS, SQL injection протекция
✅ Производительность: изображения оптимизированы, кэширование включено
✅ UI на английском языке, SPA-подобный UX с HTMX

---

## 13. Дополнительные возможности (в будущем)

- Система рейтингов и отзывов
- Wishlist функционал
- Email рассылки (новинки, специальные предложения)
- Интеграция с другими платежными системами (Stripe, PayPal)
- Система скидок и промокодов
- Analytics и tracking (Google Analytics)
- CRM интеграция
- Telegram/Email уведомления для администратора о новых заказах
- SMS уведомления клиентам о статусе доставки

---

**Дата документа:** Январь 2026  
**Версия:** 1.0  
**Статус:** Готово к разработке