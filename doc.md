Telegram mini app

### Пользователь делает селфи

пользователь делает фото на камеру телефона
нужно чтобы у приложения были права на доступ к камере
в итогу нужно получить jpeg-артефакт и передать на след шаг


### Отрисовываю “комнату” с селфи

Здесь будет отрисована комната, в комнате на стене картина, на картине селфи пользователя

Для 3-х мерного рендеринга используется это приложение:
https://github.com/brunosimon/my-room-in-3d

...


### Endpoints

фото пользователя

GET /user/me/photo
PUT /user/me/photo

корзина

GET /cart
POST /cart/items
PATCH /cart/items/{itemId}
DELETE /cart/items/{itemId}

POST /orders

каталог товаров

GET /products
GET /products/{productId}

отзывы

POST /feedback


### Pages

- main
- product
- user

