"""
High School Management System API

A super simple FastAPI application that allows students to view and sign up
for extracurricular activities at Mergington High School.
"""

from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
import os
from pathlib import Path

app = FastAPI(title="Mergington High School API",
              description="API for viewing and signing up for extracurricular activities")

# Mount the static files directory
current_dir = Path(__file__).parent
app.mount("/static", StaticFiles(directory=os.path.join(Path(__file__).parent,
          "static")), name="static")

# In-memory activity database
activities = {
   "Clube de Xadrez": {
      "description": "Aprenda estratégias e participe de torneios de xadrez",
      "schedule": "Sextas, 15h30 - 17h",
      "max_participants": 12,
      "participants": ["michael@mergington.edu", "daniel@mergington.edu"]
   },
   "Aula de Programação": {
      "description": "Aprenda fundamentos de programação e desenvolva projetos de software",
      "schedule": "Terças e quintas, 15h30 - 16h30",
      "max_participants": 20,
      "participants": ["emma@mergington.edu", "sophia@mergington.edu"]
   },
   "Educação Física": {
      "description": "Educação física e atividades esportivas",
      "schedule": "Segundas, quartas e sextas, 14h - 15h",
      "max_participants": 30,
      "participants": ["john@mergington.edu", "olivia@mergington.edu"]
    },
    "Clube de Vôlei": {
        "description": "Aprenda técnicas de vôlei e participe de jogos em equipe",
        "schedule": "Terças e quintas, 16h - 17h",
        "max_participants": 20,
        "participants": []
    },
    "Clube de Atletismo": {
        "description": "Pratique corrida, salto e outras modalidades de atletismo",
        "schedule": "Segundas e quartas, 16h - 17h",
        "max_participants": 20,
        "participants": []
    },
    "Clube de Teatro": {
        "description": "Explore interpretação, improvisação e produção teatral",
        "schedule": "Quartas, 15h30 - 17h",
        "max_participants": 15,
        "participants": []
    },
    "Oficina de Música": {
        "description": "Aprenda música e pratique instrumentos em grupo",
        "schedule": "Sextas, 15h30 - 17h",
        "max_participants": 15,
        "participants": []
    },
    "Clube de Ciências": {
        "description": "Investigue questões científicas por meio de experiências e projetos",
        "schedule": "Terças, 15h30 - 17h",
        "max_participants": 15,
        "participants": []
    },
    "Clube de Leitura": {
        "description": "Leia e discuta obras literárias com outros estudantes",
        "schedule": "Quintas, 15h30 - 17h",
        "max_participants": 15,
        "participants": []
   }
}


@app.get("/")
def root():
    return RedirectResponse(url="/static/index.html")


@app.get("/activities")
def get_activities():
    return activities


@app.post("/activities/{activity_name}/signup")
def signup_for_activity(activity_name: str, email: str):
    """Sign up a student for an activity"""
    # Validate activity exists
    if activity_name not in activities:
        raise HTTPException(status_code=404, detail="Atividade não encontrada")

    # Get the specificy activity
    activity = activities[activity_name]

    # Validate that the student is not already signed up
    if email in activity["participants"]:
        raise HTTPException(status_code=400, detail="Aluno já inscrito nesta atividade")

    # Add student
    activity["participants"].append(email)
    return {"message": f"{email} inscrito(a) em {activity_name} com sucesso"}


@app.delete("/activities/{activity_name}/signup")
def remove_participant(activity_name: str, email: str):
    """Remove a student from an activity"""
    if activity_name not in activities:
        raise HTTPException(status_code=404, detail="Atividade não encontrada")

    participants = activities[activity_name]["participants"]
    if email not in participants:
        raise HTTPException(status_code=404, detail="Aluno não inscrito nesta atividade")

    while email in participants:
        participants.remove(email)

    return {"message": f"{email} removido(a) de {activity_name} com sucesso"}
