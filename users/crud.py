#TODO Create-Read-Update-Delete
from users.schemas import CreateUser

def create_user(user_in:CreateUser) ->dict:
    user = user_in.model_dump()#model_dump - возвращает словарь из данных
    return {'success':True,
            'users_new':user,
            }
