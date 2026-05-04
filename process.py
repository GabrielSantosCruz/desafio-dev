import json

# Lendo o arquivo
with open('data.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

ignoredRecords = 0
valid_data = []

# Validando tasks
for task in data:
    if task['minutes'] <= 0:
        ignoredRecords += 1
    else:
        valid_data.append(task)

totalMinutes = sum(task['minutes'] for task in valid_data)

# Dicionários auxiliares para agrupamento rápido
tasks_dict = {}
users_dict = {}

# Processando os dados válidos
for task in valid_data:
    task_id = task['taskId']
    user_id = task['userId']
    mins = task['minutes']
    
    # Agrupando por Tarefa (2.2)
    if task_id not in tasks_dict:
        tasks_dict[task_id] = {
            "taskId": task_id,
            "taskName": task['taskName'],
            "totalMinutes": 0
        }
    tasks_dict[task_id]['totalMinutes'] += mins
    
    # Agrupando por Usuário (2.6 e 2.7)
    if user_id not in users_dict:
        users_dict[user_id] = {
            "userId": user_id,
            "userName": task['userName'],
            "totalMinutes": 0,
            "distinctTasksSet": set()
        }
    users_dict[user_id]['totalMinutes'] += mins
    users_dict[user_id]['distinctTasksSet'].add(task_id)

# Convertendo dicionários para listas para ordenação
tasks_list = list(tasks_dict.values())
users_list = list(users_dict.values())

# Calculando porcentagens (2.4)
for task in tasks_list:
    perc = (task['totalMinutes'] / totalMinutes) * 100
    task['percentage'] = f"{perc:.2f}%"

# Ordenando Tarefas: 1. totalMinutes desc, 2. taskId asc 
tasks_list.sort(key=lambda x: (-x['totalMinutes'], x['taskId']))

# Ordenando Funcionários por tempo total: 1. totalMinutes desc, 2. userId asc 
users_list_time = sorted(users_list, key=lambda x: (-x['totalMinutes'], x['userId']))

# Formatando dados para Usuário com mais tarefas (2.7)
for user in users_list:
    user['distinctTasks'] = len(user['distinctTasksSet'])
    user['taskIds'] = sorted(list(user['distinctTasksSet']))
    del user['distinctTasksSet'] # Removemos o set auxiliar pois não vai para o JSON

# Ordenando Usuários por tarefas distintas: 1. distinctTasks desc, 2. userId asc 
users_list_distinct = sorted(users_list, key=lambda x: (-x['distinctTasks'], x['userId']))

# Montando Top 3 Tasks sem o totalMinutes (2.5)
top3TasksPercentage = [
    {
        "taskId": t["taskId"],
        "taskName": t["taskName"],
        "percentage": t["percentage"]
    } for t in tasks_list[:3]
]

# Montando Top 3 Employees (2.6)
top3Employees = [
    {
        "userId": u["userId"],
        "userName": u["userName"],
        "totalMinutes": u["totalMinutes"]
    } for u in users_list_time[:3]
]

# Construindo a saída estruturada esperada (4)
output_json = {
    "totalMinutes": totalMinutes,
    "tasks": tasks_list,
    "mostWorkedTask": tasks_list[0],
    "top3TasksPercentage": top3TasksPercentage,
    "top3Employees": top3Employees,
    "mostDistinctUserOnTasks": {
        "userId": users_list_distinct[0]["userId"],
        "userName": users_list_distinct[0]["userName"],
        "distinctTasks": users_list_distinct[0]["distinctTasks"],
        "taskIds": users_list_distinct[0]["taskIds"]
    },
    "ignoredRecords": ignoredRecords
}

# Salvando no arquivo result.json (4)
with open('result.json', 'w', encoding='utf-8') as f:
    json.dump(output_json, f, ensure_ascii=False, indent=2)