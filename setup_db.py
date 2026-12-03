from sqlmodel import SQLModel, Session
from app.database import engine
from app.models import User, Store, Item

SQLModel.metadata.create_all(engine)  # creates any tables that don't exist yet

with Session(engine) as session:
    for name in ["Harsh", "Housemate 2", "Housemate 3"]:
        session.add(User(name=name))

    store = Store(name="Store A")
    session.add(store)
    session.flush()  # saves the store so it gets an id

    for item in ["Milk", "Eggs", "Bread"]:
        session.add(Item(name=item, store_id=store.id))

    session.commit()
    print("Done!")