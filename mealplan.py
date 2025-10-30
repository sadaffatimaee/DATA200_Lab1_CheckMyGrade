"""
used lambda for formatting the meals
zip to combine days and calories
enumerating days and customers

"""
from dataclasses import dataclass, field
from datetime import date
from enum import Enum
from typing import Dict, List, Optional, Iterator, Tuple

class MealType(Enum):
    BREAKFAST = "Breakfast"
    LUNCH = "Lunch"
    DINNER = "Dinner"

@dataclass
class Meal:
    name: str
    type: MealType
    calories: int

@dataclass
class BodyProfile:
    body_type: str
    height_cm: float
    current_weight_kg: float

@dataclass
class Goals:
    target_weight_kg: float
    daily_calories: int

@dataclass
class Progress:
    weights: List[float] = field(default_factory=list)
    def add_weight(self, w: float): self.weights.append(w)
    def percent_change(self) -> float:
        if len(self.weights) < 2: return 0.0
        return (self.weights[-1] - self.weights[0]) / self.weights[0] * 100

@dataclass
class MealPlan:
    week_start: date
    days: Dict[str, List[Meal]] = field(default_factory=lambda: {
        "Mon": [], "Tue": [], "Wed": [], "Thu": [], "Fri": [], "Sat": [], "Sun": []
    })
    def calories_for(self, day: str) -> int:
        return sum(m.calories for m in self.days.get(day, []))
    def __iter__(self) -> Iterator[Tuple[str, List[Meal]]]:
        return iter(self.days.items())
    def iter_meals(self) -> Iterator[Tuple[str, Meal]]:
        for d, ms in self:
            for m in ms:
                yield d, m

@dataclass
class Customer:
    id: int
    name: str
    body: BodyProfile
    goals: Goals
    progress: Progress = field(default_factory=Progress)
    meal_plan: Optional[MealPlan] = None

class MealPlanner:
    def design_plan(self, c: Customer) -> MealPlan:
        plan = MealPlan(week_start=date.today())
        split = {MealType.BREAKFAST: 0.3, MealType.LUNCH: 0.35, MealType.DINNER: 0.35}
        menu = {MealType.BREAKFAST: "Oatmeal", MealType.LUNCH: "Chicken Salad", MealType.DINNER: "Grilled Fish"}
        for day, _ in plan:
            for mt in (MealType.BREAKFAST, MealType.LUNCH, MealType.DINNER):
                plan.days[day].append(Meal(menu[mt], mt, int(c.goals.daily_calories * split[mt])))
        return plan

class HealthApp:
    def __init__(self):
        self.customers: Dict[int, Customer] = {}
        self._next_id = 1
        self.planner = MealPlanner()

    def add_customer(self, name, body_type, height_cm, weight_kg, target_weight_kg, daily_calories):
        cid = self._next_id; self._next_id += 1
        c = Customer(cid, name, BodyProfile(body_type, height_cm, weight_kg), Goals(target_weight_kg, daily_calories))
        c.progress.add_weight(weight_kg)
        self.customers[cid] = c
        return cid

    def edit_customer(self, cid, **kw):
        c = self.customers.get(cid)
        if not c: return False
        if "name" in kw: c.name = kw["name"]
        if "body_type" in kw: c.body.body_type = kw["body_type"]
        if "height_cm" in kw: c.body.height_cm = float(kw["height_cm"])
        if "current_weight_kg" in kw:
            w = float(kw["current_weight_kg"]); c.body.current_weight_kg = w; c.progress.add_weight(w)
        if "target_weight_kg" in kw: c.goals.target_weight_kg = float(kw["target_weight_kg"])
        if "daily_calories" in kw: c.goals.daily_calories = int(kw["daily_calories"])
        return True

    def delete_customer(self, cid): return self.customers.pop(cid, None) is not None
    def list_customers(self): return sorted(self.customers.values(), key=lambda c: (c.name.lower(), c.id))
    def get_customer(self, cid): return self.customers.get(cid)

    def plan_meals_for(self, cid):
        c = self.get_customer(cid)
        if not c: return False
        c.meal_plan = self.planner.design_plan(c)
        return True

    def view_details(self, cid):
        c = self.get_customer(cid)
        if not c: return "Not found"
        lines = [
            f"{c.id}: {c.name}",
            f"Body: {c.body.body_type}, {c.body.height_cm} cm, {c.body.current_weight_kg} kg",
            f"Goal: {c.goals.target_weight_kg} kg, {c.goals.daily_calories} kcal/day",
            f"Progress: {c.progress.weights} ({c.progress.percent_change():.1f}%)"
        ]
        if c.meal_plan:
            for i, (day, meals) in enumerate(c.meal_plan, start=1):
                total = sum(m.calories for m in meals)
                line = " | ".join(map(lambda m: f"{m.type.value} {m.calories}kcal", meals))
                lines.append(f"{i}.{day}: {total} kcal -> {line}")
        return "\n".join(lines)

    def weekly_report(self, cid):
        c = self.get_customer(cid)
        if not c or not c.meal_plan: return "No plan"
        days = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
        totals = [c.meal_plan.calories_for(d) for d in days]
        pairs = list(zip(days, totals))
        lines = [f"Weekly Report for {c.name}", f"Weight change: {c.progress.percent_change():.1f}%"]
        lines += [f"{d}: {t} kcal" for d, t in pairs]
        avg = sum(totals) // len(totals)
        lines.append(f"Avg/day: {avg} kcal")
        return "\n".join(lines)

def main():
    app = HealthApp()
    while True:
        print("\n1 Add  2 Edit  3 Delete  4 List  5 View  6 Plan  7 Report  8 Exit")
        ch = input("Choice: ").strip()
        if ch=="1":
            cid = app.add_customer(
                input("Name: "), input("Body type: "),
                float(input("Height: ")), float(input("Weight: ")),
                float(input("Target weight: ")), int(input("Calories: "))
            )
            print("Added ID", cid)
        elif ch=="2":
            cid=int(input("ID: ")); fields={}
            for k in ["name","body_type","height_cm","current_weight_kg","target_weight_kg","daily_calories"]:
                v=input(f"{k}: ").strip()
                if v: fields[k]=v
            print("Updated" if app.edit_customer(cid, **fields) else "Not found")
        elif ch=="3":
            print("Deleted" if app.delete_customer(int(input("ID: "))) else "Not found")
        elif ch=="4":
            for i, c in enumerate(app.list_customers(), start=1):
                print(f"{i}. {c.id} {c.name} {c.body.current_weight_kg}kg")
        elif ch=="5":
            print(app.view_details(int(input("ID: "))))
        elif ch=="6":
            print("Planned" if app.plan_meals_for(int(input("ID: "))) else "Not found")
        elif ch=="7":
            print(app.weekly_report(int(input("ID: "))))
        elif ch=="8":
            break

if __name__=="__main__": main()
