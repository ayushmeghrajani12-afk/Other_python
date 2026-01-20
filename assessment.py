# Design a Python class ClinicAppointment that manages patient appointments in a clinic. 
# The system should have the following features: 
# ➔ Book Appointment: 
# ● Prompt for patient name, age, mobile number, and preferred doctor. 
# ● Show time slots (10am, 11am, 12pm, 2pm, 3pm). 
# ● Check slot availability and confirm booking. 
# ➔ View/Cancel Appointment: 
# ● Allow patient to view or cancel their appointment using mobile number. 
# ➔ Doctor Availability: 
# ● Maintain a maximum of 3 appointments per time slot per doctor. 
# ➔ Data Persistence: 
# ● Store appointments in memory only (no files/dbs required).
    


class ClinicAppointment:
    flag=1
    dict_doctors = {
        "Dr. Alistair Finch" : {
            "10am" : 0,
            "11am" : 0,
            "12pm" : 0,
            "2pm" : 0,
            "3pm" : 0
        },
        "Dr. Evelyn Reed" : {
            "10am" : 0,
            "11am" : 0,
            "12pm" : 0,
            "2pm" : 0,
            "3pm" : 0
        },
        
        "Dr. Marcus Chen" : {
            "10am" : 0,
            "11am" : 0,
            "12pm" : 0,
            "2pm" : 0,
            "3pm" : 0
        },

        "Dr. Sophia Rodriguez" :{
            "10am" : 0,
            "11am" : 0,
            "12pm" : 0,
            "2pm" : 0,
            "3pm" : 0
        },

        "Dr. Samuel Miller" :{
            "10am" : 0,
            "11am" : 0,
            "12pm" : 0,
            "2pm" : 0,
            "3pm" : 0
        }
        

    }
    # Dr. Alistair Finch, Dr. Evelyn Reed, Dr. Marcus Chen, Dr. Sophia Rodriguez, Dr. Samuel Miller, Dr. Lena Petrova, Dr. Javier Torres

    def to_collect_information(self):
        name = input("Please Enter Your Name :")
        age = int(input("Please Enter Your Age :"))
        mobile_number = int(input("Please Enter Your Mobile Number :"))
        print("Please Select the Doctor From the Below List ..........")
        for i in self.dict_doctors:
            print(i)
        while(True):
            prefered_doctor = input("Please Enter the Prefered Doctor Name :").lower()
            list_doctor_adjust = ["Dr. Alistair Finch","dr.alistairfinch","drfinch","dralistair","dr.finch","finch","alistair","dr.alistair","evelyn","reed", "Dr. Evelyn Reed","dr.Evelyn Reed","dr.evelyn","dr.reed","drevelyn","drreed","marcus", "Dr. Marcus Chen","chen","dr.marcuschen","drmarcus","drchen","dr.marcus","dr.chen", "Dr. Sophia Rodriguez","sophia","rodriguez", "dr.sophiarodriguez","dr.sophia","dr.rodriguez","drsophia","drrodriguez","dr.samuelmiller","dr.samuel","samuel","miller","dr.miller","drsamuel","drmiller"]
            another_list_adjust = {
                "Dr. Alistair Finch" : [
                    "dr.alistairfinch","drfinch","dralistair","dr.finch","finch"
                ]
                ,
                "Dr. Evelyn Reed" : [
                    "evelyn","reed", "Dr. Evelyn Reed","dr.evelynreed","dr.evelyn","dr.reed","drevelyn","drreed"
                ]
                ,
                "Dr. Marcus Chen" : [
                    "marcus", "Dr. Marcus Chen","chen","dr.marcuschen","drmarcus","drchen","dr.marcus","dr.chen"
                ]
                ,
                "Dr. Sophia Rodriguez" : [
                     "Dr. Sophia Rodriguez","sophia","rodriguez", "dr.sophiarodriguez","dr.sophia","dr.rodriguez","drsophia","drrodriguez"
                ]
                ,
                "Dr. Samuel Miller" : [
                    "dr.samuelmiller","dr.samuel","samuel","miller","dr.miller","drsamuel","drmiller"
                ]

            }
            if prefered_doctor in list_doctor_adjust:

                    for key, aliases in another_list_adjust.items():
                        if prefered_doctor in aliases:
                            print(f"Do You Want to Confirm the Doctor {key}? \n If Yes then enter y if no enter n :")
                            choice = input("Enter :")
                            if choice == 'y' :
                                print("Please Select the Slot from below choices :",self.dict_doctors[key])
                                choice1 = input("Enter :")
                                for i in self.dict_doctors[key].keys():
                                    if choice1 == i:
                                        if self.dict_doctors[key][choice1] == 3:
                                            print("The Selected Slot is full!!")
                                            break
                                        self.dict_doctors[key][choice1]+=1
                                        print(self.dict_doctors[key][choice1])
                                        flag=0
                                        break
                                if flag==1:
                                    print("Please Enter a Vaild Time Slot!!")
            print(f"Your Appointment with {key} is booked at {choice1}")
            break         
                    
    def view_cancel(self):
        print("Do You Want To Cancel The Appointment??\n if yes enter y if no enter n")
        choice3 = input("Enter :")
        if choice3 == 'y':
            self.dict_doctors[key][choice1]-=1
            print(f"Your Appointment with {key} is cancelled!!")

        
        
                                 
            





obj1 = ClinicAppointment()
obj1.to_collect_information()
obj1.view_cancel()