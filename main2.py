#take two number inputs from the user regarding weight in kgs and height in centimetres.Calculate BMI using formula BMI=weight/(height/100)**2. If BMI< = 18.4 print("you are underweight.
#If BMI< = 24.9 print("you are Healthy.If BMI< = 29.9 print("you are overweight.If BMI< = 34.9 print("you are serverly overweight. Else you are obese
weight=int(input("Please enter your weight"))
height=int(input("Please enter your height"))
BMI=weight/(height/100)**2
if BMI<18.4:
    print("You are underweight")
elif BMI<24.9:
    print("You are Healthy")
elif BMI<29.9:
    print("You are overweight")
elif BMI<34.9:
    print("You are serverly overweight")
else:
    print("You are obese")