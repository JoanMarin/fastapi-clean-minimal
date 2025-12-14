1. **SOLID:**
    * Dé un ejemplo concreto en Python (pseudocódigo o código) de cómo aplicaría el principio de Inversión de Dependencias (DIP) al conectar una base de datos o una API externa.

    El Principio de Inversión de Dependencias sugiere que las abstracciones no dependan de detalles; los detalles deben depender de abstracciones.

    EJ:
    Esta capa no sabe si los datos van a una base de datos, a una API externa o a un mock:
        from typing import Protocol

        class OrderRepository(Protocol):
            def save(self, order: dict) -> None:
                ...

    El servicio no importa SQLAlchemy, requests, HTTP, ni detalles técnicos.
        class OrderService:
            def __init__(self, repository: OrderRepository):
                self.repository = repository

            def create_order(self, order: dict) -> None:
                if order["total"] <= 0:
                    raise ValueError("Invalid order total")

                self.repository.save(order)
    Esta clase sí conoce los detalles técnicos.
        class SqlOrderRepository:
            def save(self, order: dict) -> None:
                # aquí iría SQLAlchemy, cursor.execute, etc.
    Uso:
        # Puede cambiarse por algo como ApiOrderRepository() sin modificar OrderService
        repository = SqlOrderRepository()
        service = OrderService(repository)
        service.create_order({"total": 100})

2. **Odoo ORM:**
    * En el contexto de Odoo, explique la diferencia entre `_inherit` y `_inherits`. ¿En qué caso usaría cada uno para extender la funcionalidad de un modelo existente como `sale.order`?

    `_inherit`: Extiende un modelo ya existe, donde se pueden agregar nuevos campos y metodos, o cambiar el comportamiento de estos campos y metodos ya existentes, en el caso de del modelo `sale.order` lo he utilizado para agregar nuevos campos o para cambiar el flujo del metodo `action_confirm`.
    `_inherits`: Es utilizado para crear un nuevo modelo a partir de otro ya existente, lo que hace que exista una nueva tabla donde solo estaran los campos nuevos pero enlazado a un registro de la tabla base, es util para agregar una funcionalidad particular que el modelo original no debe acceder, por ejemplo quiero crear un menu al modelo `sale.order.subscription` donde pueda agregar las ordenes de subcsripcion, y estas ordenes tendran un procesamiento totalmente diferente al procesamiento del modelo original aunque la base de todo sea `sale.order`.

3. **Gestión de Dependencias y Git:**
    * Sabemos que la forma de manejar los paquetes y las dependencias de los proyectos de Python es con un `requirements.txt`, ¿Qué opciones de mejora sugiere para el manejo de paquetes y por qué?

    Como el archivo `requirements.txt` tiene como desventaja principal la no seperacion de paquetes de produccion y paquetes de desarrollo, una propuesta de mejora basica podria ser tener los archivos base.txt, develop.txt y production.txt donde se separa lo que se usa en cada entorno.
    Una mejora mas profesional seria usar los archivos pyproject.toml y poetry.lock para especificar mejor las dependencias de cada ambiente y restringir las versiones tanto de los paquetes base como sus dependencias de una forma bastante entendible y ordena, obviamente esto implica tomarse un poco mas de tiempo en la revision de estas depedencias para configurarlo adecuadamente.

    * Describa brevemente su flujo de trabajo ideal en Git (Branching model) y qué considera una "buena práctica" al escribir un mensaje de commit.

    A nivel de ramas principales tendria 3, main (o production), staging, y develop:
        `main`: Con esta rama siempre estaria la base de datos de producción, y solo estaria el codigo que haya pasado todas las revisones de calidad.
        `staging`: Deberia ser una rama conectada a una copia de la base de datos de producción con funcionalidades como los correos y otras conexiones deshabilitadas para no enviar informacion de prueba a los usuarios del sistema de producción, o se pueden habilitar estas funcionalidades pero debe tener algun mecanismos para que se usen correos o instancias de pruebas en vez de las de producción. La informacion real del sistema es util para poder ensayar funcionalidades probadas en la rama develop y poder tener un nivel mas de comprobación, ya que hay ocasiones que la información de prueba no es tan elaborada y por eso no se identifican fallas que en esta rama podrian salir a la luz.
        `develop`: A esta rama llegarian todas las funcionalidades nuevas o correccion de errores para ser probadas, una vez que pasen las pruebas funcionales pueden pasar a la rama de staging.

    La rama staging puede ser opcional si no se quiere complicar tanto el flujo, se confia en las pruebas de la etapa delevop, o no hay tantos desarrolladores al mismo tiempo.

    Existirian mas ramas nacientes de la rama main cada vez que un desarrollador o equipo se inicie con una nueva funcionalidad o una correción:
        feature/<descripcion>
        fix/<descripcion>
    Al terminar mandan un merge de esta rama a develop para comenzar el ciclo de pruebas.
    Para los mensajes de commit, la estructura [TIPO] <mensaje corto> me parece adecuada:
        FEAT → Nueva funcionalidad
        FIX → Bug
        REF → Refactor sin cambio funcional
        TEST → Tests

4. **Tipado y Genéricos:**
    * Explique la utilidad de usar `Generic[T]` y `TypeVar` en Python. Dé un ejemplo breve de una función o clase donde el uso de genéricos mejore la seguridad del tipo y la reutilización del código.

    Se recomienda cuando el proyecto tiene type checker y hay varios modelos que comparten el mismo funcionamiento, sirve para identificar mas facil el modelo que se retorna y evita errores al encadenar metodos.

    EJ:
        from typing import Generic, TypeVar
        from pydantic import BaseModel

        T = TypeVar("T", bound=BaseModel)

        class Repository(Generic[T]):
            def get(self, id: int) -> T:
                ...
    Uso:
        class Order(BaseModel):
            id: int
            total: float

        repo = Repository[Order]()
        order = repo.get(1)
        reveal_type(order)  # Order

5. **Arquitectura:**
   * ¿Por qué es importante que la capa de `services` (Lógica de Negocio) no importe nada de la capa de `routers` (Infraestructura Web)?

   Romperia el principio de inversion de de depencias ya que los `services` son modulos de alto nivel y solo deberian llamar a los que esten en un nivel mas alto como `domain`, las routers deberian de llamar a los `services` no al reves. Al romper este principio, se vuelve dificil de probar, la reutilizacion se vuelve nula.
