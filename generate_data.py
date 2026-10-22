"""Generates the four seed CSV datasets (run once: python generate_data.py)."""
import random
from datetime import date, timedelta
import pandas as pd

random.seed(17)
names = ["Aarav","Diya","Rohan","Meera","Karthik","Ananya","Vikram","Sneha","Arjun","Priya",
         "Ishaan","Kavya","Rahul","Neha","Aditya","Lakshmi","Sanjay","Pooja","Varun","Divya"]
skills = [  # name, category, difficulty, mode, demand
 ("Python Programming","Technology","Intermediate","Online","High"),
 ("Web Development","Technology","Intermediate","Online","High"),
 ("Data Analysis","Technology","Advanced","Hybrid","High"),
 ("Guitar","Music","Beginner","In-person","Medium"),
 ("Classical Singing","Music","Advanced","In-person","Low"),
 ("Keyboard","Music","Beginner","Hybrid","Medium"),
 ("Spanish","Language","Beginner","Online","High"),
 ("French","Language","Intermediate","Online","Medium"),
 ("Telugu Conversation","Language","Beginner","Hybrid","Medium"),
 ("Sketching","Arts","Beginner","In-person","Medium"),
 ("Digital Painting","Arts","Intermediate","Online","High"),
 ("Photography","Arts","Intermediate","Hybrid","High"),
 ("Yoga","Fitness","Beginner","Hybrid","High"),
 ("Strength Training","Fitness","Intermediate","In-person","Medium"),
 ("Baking","Cooking","Beginner","In-person","Medium"),
 ("South Indian Cooking","Cooking","Intermediate","In-person","High"),
 ("Public Speaking","Business","Intermediate","Hybrid","High"),
 ("Excel for Business","Business","Beginner","Online","High"),
 ("Digital Marketing","Business","Advanced","Online","Medium"),
 ("Resume Writing","Business","Beginner","Online","Low")]

sk = pd.DataFrame([[f"S{i+1:03d}",*s] for i,s in enumerate(skills)],
    columns=["Skill ID","Skill Name","Category","Difficulty","Learning Mode","Demand"])

prov = pd.DataFrame([[f"P{i+1:03d}", n, skills[i][0], skills[i][1], random.randint(1,15),
    random.choice(["Weekdays","Weekends","Evenings","Flexible"]), round(random.uniform(3.2,5.0),1)]
    for i,n in enumerate(names)],
    columns=["Provider ID","Name","Skill","Category","Experience","Availability","Rating"])

rows=[]; start=date(2025,10,1)
for i in range(32):
    p = prov.sample(1).iloc[0]
    learner = random.choice([n for n in names if n != p["Name"]])
    req = random.choice([s[0] for s in skills if s[0] != p["Skill"]])
    d = start + timedelta(days=random.randint(0,330))
    st_ = random.choices(["Completed","In Progress","Accepted","Requested","Cancelled"],[6,1,1,1.2,1])[0]
    rows.append([f"E{i+1:03d}",p["Name"],learner,p["Skill"],req,d.isoformat(),st_])
ex = pd.DataFrame(rows,columns=["Exchange ID","Provider","Learner","Skill Offered","Skill Requested","Date","Status"])

comments = {5:["Excellent session, learned a lot!","Very patient and clear teacher.","Highly recommended partner."],
            4:["Good session, well structured.","Helpful and friendly.","Learned the basics quickly."],
            3:["Okay, could be better organised.","Average session.","Useful but rushed."],
            2:["Not what I expected.","Session started late."]}
rv=[]
for _,e in ex[ex["Status"]=="Completed"].iterrows():
    r = random.choices([5,4,3,2],[4,4,2,0.6])[0]
    d = date.fromisoformat(e["Date"]) + timedelta(days=random.randint(1,5))
    rv.append([f"R{len(rv)+1:03d}",e["Exchange ID"],e["Learner"],e["Skill Offered"],r,d.isoformat(),random.choice(comments[r])])
rev = pd.DataFrame(rv,columns=["Review ID","Exchange ID","Reviewer","Skill","Rating","Date","Comment"])

for df,f in [(prov,"skill_providers"),(sk,"skills"),(ex,"skill_exchanges"),(rev,"reviews_ratings")]:
    df.to_csv(f"data/{f}.csv",index=False); print(f,len(df))
