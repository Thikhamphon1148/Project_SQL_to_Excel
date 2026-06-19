import  sqlalchemy as sa 
def get_engine(database_url):
    return sa.create_engine(database_url)