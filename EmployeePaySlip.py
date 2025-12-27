def CalPaySlip(EmpNo,EmpName,EmpDsg,BasicSal):
    if(BasicSal>=10000):
        DA = 0.20 * BasicSal
        TA = 0.10 * BasicSal
        HRA = 0.09 * BasicSal
        MA = 0.10 * BasicSal
        #Deductions:
        LIC = 0.02 * BasicSal
        GPF = 0.01 * BasicSal
    else:
        DA = 0.10 * BasicSal
        TA = 0.075 * BasicSal
        HRA = 0.06 * BasicSal
        MA = 0.01 * BasicSal
        #Deductions:
        LIC = 0.015 * BasicSal
        GPF = 0.005 * BasicSal
    #Net Calculation

    GrossSalary = (BasicSal + DA + TA + HRA + MA)
    Deductions = LIC + GPF
    NetSalary = GrossSalary - Deductions
    print("="*50)
    print("\t\tEmployee Pay Slip")
    print("="*50)
    print("\tEmployee Number : {}".format(EmpNo))
    print("\tEmployee Name : {}".format(EmpName))
    print("\tEmployee Designation : {}".format(EmpDsg))
    print("\tEmployee Basic Salary : {}".format(BasicSal))
    print("-"*50)
    print("Allowances:")
    print("\tDA (20%/10%) : {}".format(DA))
    print("\tTA (10%/7.5%) : {}".format(TA))
    print("\tHRA (9%/6%) : {}".format(HRA))
    print("\tMA (1%) : {}".format(MA))
    print("Deductions:")
    print("\tLIC (2%/1.5%) : {}".format(LIC))
    print("\tGPF (1%/0.5%) : {}".format(GPF))
    print("-"*50)
    print("\tGross Salary   : {}".format(GrossSalary))
    print("\tTotal Deduction  : {}".format(Deductions))
    print("\tNet Salary     : {}".format(NetSalary))

#Main Program
while True:
    try:
        EmpNo = input("Enter the Employee Number: ")
        EmpName = input("Enter the Employee Name: ")
        EmpDsg = input("Enter the Employee Designation: ")
        BasicSal = float(input("Enter the Employee Salary: "))
        if(BasicSal <= 0):
            print("Basic salary must be a positive number.")
        else:
            CalPaySlip(EmpNo,EmpName,EmpDsg,BasicSal)
            break
    except ValueError:
        print("Invalid input! Please enter numeric value for salary")