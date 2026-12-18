from datetime import date, timedelta


class CourseInfoTool:
    def __init__(self):
        # Catalogo simulato
        self.courses = {
            "Guida sicura": ("Frenata e controllo sul bagnato", 4, 150),
            "Guida sportiva": ("Traiettorie e punti di frenata in pista", 6, 290),
            "Drift": ("Controllo della sbandata in area chiusa", 3, 220),
            "Rally": ("Guida su sterrato in circuito", 5, 350),
            "GT in pista": ("Sessioni in una GT con istruttore", 2, 390),
        }

    def get_info(self, course_name=None):
        rows = []
        for name, (description, hours, price) in self.courses.items():
            if not course_name or name.lower() == course_name.strip().lower():
                rows.append(f"{name} - {description}, {hours} ore, {price} €")
        return "\n".join(rows) or "Corso assente. Corsi disponibili: " + ", ".join(self.courses)


class ScheduleTool:
    def __init__(self):
        today = date.today()
        self.classes = [
            ("Guida sicura", today + timedelta(days=7), 8),
            ("Guida sportiva", today + timedelta(days=10), 4),
            ("Drift", today + timedelta(days=14), 3),
            ("Rally", today + timedelta(days=21), 6),
            ("GT in pista", today + timedelta(days=28), 2),
        ]

    def get_classes(self, course_name=None, start_date=None):
        rows = []
        for name, day, spots in self.classes:
            if course_name and course_name.strip().lower() != name.lower():
                continue
            if start_date and day.isoformat() < start_date:
                continue
            rows.append(f"{name} - {day} - {spots} posti liberi")
        return "\n".join(rows) or "Nessun corso in programma con questi filtri."


class BookingTool:
    def __init__(self):
        today = date.today()
        self.available_slots = {
            (str(today + timedelta(days=1)), "10:00"): "Luca Rossi",
            (str(today + timedelta(days=2)), "15:30"): "Anna Bianchi",
            (str(today + timedelta(days=3)), "11:00"): "Marco Verdi",
        }

    def book_consultation(self, date=None, time=None):
        if date and time:
            instructor = self.available_slots.pop((date, time), None)
            if instructor:
                return f"Colloquio simulato confermato con {instructor} il {date} alle {time}."
        slots = [f"{day} alle {hour} con {name}"
                 for (day, hour), name in self.available_slots.items()]
        return "Nessuna prenotazione effettuata. Disponibilità: " + (", ".join(slots) or "esaurite")
