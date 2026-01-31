#first project
while True:
    f=int(input('''choose the option = 
1. 🎉 continue
2. 🎉 EXIT
enter your option here = '''))
    if f==1:
        c=int(input('''In which unit do you want to enter the height :
 1️⃣ . centimeter
 2️⃣ . metre
 3️⃣ . inch
 4️⃣ . feet
Enter the dight of the following = '''))
        if c==1:
            a= float(input(" 🏋🏻‍♀️ enter the height (in centimeters) = "))
            x=a/100
        elif c==2:
            x= float(input(" 🏋🏻‍♀️ enter the height (in metres) = "))
        elif c==3:
            a= float(input(" 🏋🏻‍♀️ enter the height (in inch) = "))
            x=a*0.0254
        elif c==4:
            a= float(input(" 🏋🏻‍♀️ enter the height (in feet) = "))
            x=a*0.3048
        d=int(input('''In which unit do you want to enter the weight :
 1️⃣ . miligram
 2️⃣ . gram
 3️⃣ . decagram
 4️⃣ . kilogram
Enter the dight of the following = '''))
        if d==1:
            e= float(input(" 🏋🏻‍♂️ enter the weight (in miligram) = "))
            y=e/1000000
        elif d==2:
            e= float(input(" 🏋🏻‍♂️ enter the weight (in gram) = "))
            y=e/1000
        elif d==3:
            e= float(input(" 🏋🏻‍♂️ enter the weight (in decagram) = "))
            y=e/100
        elif d==4:
            y= float(input(" 🏋🏻‍♂️ enter the weight (in kilogram) = "))
        bmi= y/x**2
        print("your bmi is ",bmi) 
        if bmi<16.0:
            print("you are underweight 😱 (severe thinness)")
        elif bmi>16.0 and bmi<16.9:
            print("you are underweight 🥵 (modrate thinness)")
        elif bmi>17.0 and bmi<18.4:
            print("you are underweight 😥 (mild thinness)")
        elif bmi>18.5 and bmi<24.9:
            print("you are normal 😎 ")
        elif bmi>25.0 and bmi<29.9:
            print("you are overweight 😤 (pre-obuse)")
        elif bmi>30.0 and bmi<34.9:
            print("you are obused 😥 (class I)")
        elif bmi>35.0 and bmi<39.9:
            print("you are obused 🥵 (class II)")
        else: 
            print("you are obused 😱 (class III)")
        
        if bmi<18.4:
            a = 18.6*x**2
            b=a-y
            g=round(b) 
            print("you want to increase approximetly ",g,"Kg")
            print("you want to increase exectly ",b,"Kg")
            print("you need to do : eating of food 🍱 ,sleep 🧚🏻‍♂️ ")
        elif bmi>25.0 and  bmi<39.9:
            a = 30.1*x**2
            b=y-a
            g=round(b)
            print("you want to decrease approximetly ",g,"Kg")
            print("you want to decrease exectly ",b,"Kg")
            print("you should do : cycling  🚴🏻‍♂️ , running 🏃🏻‍♂️ ")
        else:
            print("you have perfect weight ")
            print("thank you")
            print("you should maintain the weight 😏 ") 
    elif f==2:
        print("thank you!")
        break
    else:
        print(" 🎃 you have entered invailed digit 🎃 ")
