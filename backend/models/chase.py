from db.database import Base
from sqlalchemy import Column, Integer, String, Float

class ChaseHistory(Base):
    __tablename__ = "chase_history"

    id = Column(Integer, primary_key=True, index=True)
    description = Column(String, index=True)
    amount = Column(Float)
    category = Column(String, index=True)

# Function to import Excel data into ChaseHistory table
# def import_chase_history_from_excel(file_path, session):
#     """
#     Imports data from an Excel file into the ChaseHistory table.
#     file_path: Path to the Excel file.
#     session: SQLAlchemy session.
#     """
#     import pandas as pd
#     df = pd.read_excel(file_path)
#     for _, row in df.iterrows():
#         chase_record = ChaseHistory(
#             description=row['description'],
#             amount=row['amount'],
#             category=row['category']
#         )
#         session.add(chase_record)
#     session.commit()
