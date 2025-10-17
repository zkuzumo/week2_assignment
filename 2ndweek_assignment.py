n=input("enter athlete's name: ")
w=float(input("enter athlete's weight: "))
h=float(input("enter athlete's height: "))
age=int(input("enter athlete's age: "))
g=input("enter athlete's gender(M/F): ")
s_t=int(input("enter athlete's sport type (1=endurance,2=strengh,3=mixed): "))
t_h=int(input("enter athlete's training hours per week: "))
p_in=float(input("enter athlete's protein intake per day(g/day): "))
c_f_p=float(input("enter athlete's current body fat percentage: "))
t_f_p=float(input("enter athlete's target body fat percentage: "))

bmi=w/(h**2)
is_male=(g=="M")
is_female=(g=="F")
bmr_male=88.362 + (13.397*w)+(4.799*h*100)-(5.677*age)
bmr_female=447.593 + (9.247*w)+(3.098*h*100)-(4.330*age)
bmr=(is_male*bmr_male) + (is_female*bmr_female)
sport_multiplier=(s_t ==1)*1.8+(s_t ==2)*1.9+(s_t ==3)*2.0
tdee=bmr*sport_multiplier
lean_body_mass=w*(1-c_f_p/100)
fat_mass=w-lean_body_mass
recommended_protein=lean_body_mass*2.2
protein_ratio=p_in/recommended_protein
bodyfat_to_change=(c_f_p-t_f_p)*w/100

bmi_athlete_ok= 20 <= bmi <= 27
training_adequate=t_h >= 5
male_range=6<=c_f_p<=17
female_range=16<=c_f_p<=24
current_bf_ok=(g=="M" and male_range) or (g=="F" and female_range)
target_bf_ok=(g=="M" and 6<=t_f_p<=17) or (g=="F" and 16<=t_f_p<=24)
protien_sufficient=0.9<=protein_ratio<=1.2
protien_low=protein_ratio<0.9
protien_high=protein_ratio>1.2
performance_ready=current_bf_ok and training_adequate and protien_sufficient

print("\n===Athlete Performance Report===")
print()
print(f"Name                   : {n}")
print(f"Gender                 : {g}\nAge                    : {age}")
print(f"Weight                 : {w} kg\nHeight                 : {h} m\nBMI                    : {bmi:.2f}")
print(f"Current bf             : {c_f_p}%\nTarget bf              : {t_f_p}%")
print(f"Lean body mass         : {lean_body_mass:.2f}kg\nFat mass               : {fat_mass     :.2f}kg")
print(f"Body fat to lose/gain  : {bodyfat_to_change:.2f}kg")
print(f"BMR                    : {bmr:.2f}")
print(f"Sport multiplier       : {sport_multiplier}")
print(f"Athlete tdee           : {tdee:.2f}")
print(f"Recommendation Protein : {recommended_protein:.2f}g/day")
print(f"Protein Adequacy Ratio : {protein_ratio:.2f}")
print("\n===Status Indicators===")
print()
print(f"BMI appropriate           : {bmi_athlete_ok}")
print(f"Training adequate         : {training_adequate}")
print(f"Current body fat in range : {current_bf_ok}")
print(f"Target body fat realistic : {target_bf_ok}")
print(f"Protein sufficient        : {protien_sufficient}")
print(f"Protein low               : {protien_low}")
print(f"Protein high              : {protien_high}")
print(f"Performance ready         : {performance_ready}")