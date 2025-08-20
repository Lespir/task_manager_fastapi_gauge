import requests
from getgauge.python import step, data_store
from uuid import UUID

def handle_response(response):
    """Обработчик ответов от API."""
    if response.status_code >= 400:
        print(f"Ошибка запроса: {response.status_code} {response.text}")
    response.raise_for_status()
    return response.json()

@step("Приложение запущено и доступно по адресу <base_url>")
def set_base_url(base_url):
    data_store.spec["base_url"] = base_url
    try:
        response = requests.get(f"{base_url}/docs")
        response.raise_for_status()
        print("Приложение успешно запущено.")
    except requests.exceptions.RequestException as e:
        raise ConnectionError(f"Не удалось подключиться к приложению по адресу {base_url}. Убедитесь, что оно запущено. Ошибка: {e}")

@step("Создать задачу с названием <title> и описанием <description>")
def create_task(title, description):
    base_url = data_store.spec["base_url"]
    payload = {"title": title, "description": description}
    response = requests.post(f"{base_url}/tasks/", json=payload)
    task_data = handle_response(response)
    data_store.scenario["created_task"] = task_data
    data_store.scenario["task_uuid"] = task_data["uuid"]

@step("Проверить, что задача была создана успешно и её статус <status>")
def verify_task_creation(status):
    task = data_store.scenario["created_task"]
    assert task is not None, "Задача не была создана"
    assert task["status"] == status, f"Ожидался статус '{status}', но получен '{task['status']}'"
    print(f"Задача {task['uuid']} успешно создана со статусом '{status}'.")

@step("Получить список всех задач и убедиться, что в нем есть <title>")
def verify_task_in_list(title):
    base_url = data_store.spec["base_url"]
    response = requests.get(f"{base_url}/tasks/")
    tasks = handle_response(response)
    assert any(task["title"] == title for task in tasks), f"Задача с названием '{title}' не найдена в списке"
    print(f"Задача '{title}' найдена в общем списке.")

@step("Обновить задачу, установив статус <new_status>")
def update_task_status(new_status):
    base_url = data_store.spec["base_url"]
    task_uuid = data_store.scenario["task_uuid"]
    payload = {"status": new_status}
    response = requests.patch(f"{base_url}/tasks/{task_uuid}", json=payload)
    data_store.scenario["updated_task"] = handle_response(response)

@step("Проверить, что статус задачи изменился на <new_status>")
def verify_task_status_update(new_status):
    updated_task = data_store.scenario["updated_task"]
    assert updated_task["status"] == new_status, f"Ожидался статус '{new_status}', но получен '{updated_task['status']}'"
    print(f"Статус задачи успешно обновлен на '{new_status}'.")

@step("Удалить созданную задачу")
def delete_created_task():
    base_url = data_store.spec["base_url"]
    task_uuid = data_store.scenario["task_uuid"]
    response = requests.delete(f"{base_url}/tasks/{task_uuid}")
    assert response.status_code == 204, f"Ожидался статус 204, но получен {response.status_code}"
    print(f"Задача {task_uuid} успешно удалена.")

@step("Убедиться, что задача была удалена")
def verify_task_deletion():
    base_url = data_store.spec["base_url"]
    task_uuid = data_store.scenario["task_uuid"]
    response = requests.get(f"{base_url}/tasks/{task_uuid}")
    assert response.status_code == 404, f"Ожидался статус 404, но получен {response.status_code}"
    print(f"Задача {task_uuid} действительно удалена.")

@step("Попытаться получить задачу с несуществующим UUID <uuid>")
def attempt_to_get_nonexistent_task(uuid):
    base_url = data_store.spec["base_url"]
    response = requests.get(f"{base_url}/tasks/{uuid}")
    data_store.scenario["error_response"] = response

@step("Проверить, что сервер вернул ошибку <status_code>")
def verify_error_response(status_code):
    response = data_store.scenario["error_response"]
    assert response.status_code == int(status_code), f"Ожидался статус {status_code}, но получен {response.status_code}"
    print(f"Сервер корректно вернул ошибку {status_code}.")
