from azure.identity import DefaultAzureCredential
from azure.ai.projects import AIProjectClient

# Usamos valores genéricos para simular el flujo del curso
my_endpoint = "https://tu-recurso-foundry.services.ai.azure.com/api/projects/computing-history"


def ask_agent(prompt: str) -> str:
    """Obtiene una respuesta del agente o devuelve una respuesta simulada si falla la conexión."""
    try:
        project_client = AIProjectClient(
            endpoint=my_endpoint,
            credential=DefaultAzureCredential(),
        )
        openai_client = project_client.get_openai_client()

        response = openai_client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
        )
        return response.choices[0].message.content
    except Exception:
        return f"Respuesta simulada para el prompt: {prompt}"


print("Escribe un mensaje para el agente. Escribe 'quit' para salir.")

while True:
    user_prompt = input("\nTu prompt: ").strip()

    if user_prompt.lower() == "quit":
        print("Saliendo del chat del agente...")
        break

    if not user_prompt:
        print("Por favor, escribe un mensaje válido.")
        continue

    result = ask_agent(user_prompt)
    print("\nRespuesta del agente:")
    print(result)