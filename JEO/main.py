import os
import math

os.system('color F0')

#bengüpython2021

class Style:
    BLACK = '\033[30m'
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'
    UNDERLINE = '\033[4m'
    RESET = '\033[0m'


print("WELCOME!", "All rights reserved.", "Bengü Özsubaşı", sep="\n")
print("GEODESIC CALCULATIONS")
print("Enter after typing the password.")
Sifre = 'BNGOZS'
Kullanici = input("Password=")

if Sifre == Kullanici:


    while 1:
        os.system("cls")
        print("\nLogin completed successfully. \n\n\nMenu= 1\nFor Normal Section (Normal Kesit) = 2"
              "\nNormal Section (Long) = 3\nFor Target Height Reduction (Hedef Yuksekligi) = 4\n"
              "Geodetic Orthogonal Coordinate Calculation = 5\nExit= 0")
        soru = int(input("Please write the number of your choice="))

        if soru == 1:
            input("ENTER to return to the main menu please.")
            print("NORMAL SECTION")
            c = float(6399593.626)
            e12 = float(0.0067394968)

            print("Enter the values in degrees.")

            print("Latitude= Phi, longitude= Lambda")

            phi1 = float(input('Latitude 1='))
            lambda1 = float(input('longitude 1='))
            phi2 = float(input('Latitude 2='))
            lambda2 = float(input('longitude 2='))

            deltalambda = lambda2 - lambda1

            print("deltalambda=", deltalambda)

            phi1 = float(phi1 * (math.pi / 180.0))
            lambda1 = float(lambda1 * (math.pi / 180.0))
            phi2 = float(phi2 * (math.pi / 180.0))
            lambda2 = float(lambda2 * (math.pi / 180.0))
            deltalambda = float(deltalambda * (math.pi / 180.0))
            print("phi1 radian = ", phi1)
            print("lambda1 radian = ", lambda1)
            print("phi2 radian = ", phi2)
            print("lambda2 radian = ", lambda2)
            print("deltalambda radian = ", deltalambda)

            N1 = float(c / (math.sqrt(1 + e12 * (math.cos(phi1) ** 2))))
            N2 = float(c / (math.sqrt(1 + e12 * (math.cos(phi2) ** 2))))
            print("N1 = ", N1)
            print("N2 = ", N2)

            n1 = float(e12 * ((math.cos(phi1)) ** 2))
            n2 = float(e12 * ((math.cos(phi2)) ** 2))
            print("eta kare 1 = ", n1)
            print("eta kare 2 = ", n2)

            V1 = float(1+math.sqrt(n1))
            V2 = float(1 + math.sqrt(n2))

            X = float((-math.sin(phi1)) * (N2 * math.cos(phi2) * math.cos(deltalambda) - N1 * (math.cos(phi1))) + (
                    (math.cos(phi1) / (1 + e12)) * (N2 * math.sin(phi2) - N1 * math.sin(phi1))))
            Y = float(N2 * math.cos(phi2) * math.sin(deltalambda))
            Z = float((math.cos(phi1)) * (N2 * (math.cos(phi2)) * (math.cos(deltalambda)) - N1 * (math.cos(phi1))) + (
                    (math.sin(phi1) / (1 + e12)) * (N2 * math.sin(phi2) - N1 * math.sin(phi1))))
            print("Ellipsoid Coordinates = ")
            print("X (m) = ", X, "\nY (m) = ", Y, "\nZ 8 (m) = ", Z)

            k = float(math.sqrt((X ** 2) + (Y ** 2) + (Z ** 2)))
            print("k = ", k)

            alfa = float((math.atan(Y / X)) * (180 / math.pi))

            if Y < 0 and X < 0:
                alfa = alfa + 180
            elif (Y > 0) and (X < 0):
                alfa = alfa + 180
            elif (Y < 0) and (X > 0):
                alfa = alfa + 360
            else:
                alfa = alfa

            print("alfa (degree) = ", alfa)

            R = 6371000
            SN = float(k+((k**3)/((R**2)*24)))
            print("SN (normal section lenght) = ", SN)

            input("The account has been successfully completed. ENTER.")

        elif soru == 3:
            print("NORMAL SECTION (LONG)")
            c = float(6399593.626)
            e12 = float(0.0067394968)
            print("Enter the values in degrees.")

            print("Latitude= Phi, longitude= Lambda")

            phi1 = float(input('Latitude 1 = '))
            lambda1 = float(input('longitude 1 = '))
            phi2 = float(input('Latitude 2 = '))
            lambda2 = float(input('longitude 2 = '))
            h1 = float(input('Height 1 = '))
            h2 = float(input('Height 2 = '))

            deltalambda = lambda2 - lambda1

            print("deltalambda=", deltalambda)

            phi1 = float(phi1 * (math.pi / 180.0))
            lambda1 = float(lambda1 * (math.pi / 180.0))
            phi2 = float(phi2 * (math.pi / 180.0))
            lambda2 = float(lambda2 * (math.pi / 180.0))
            deltalambda = float(deltalambda * (math.pi / 180.0))
            print("phi1 radian = ", phi1)
            print("lambda1 radian = ", lambda1)
            print("phi2 radian = ", phi2)
            print("lambda2 radian = ", lambda2)
            print("deltalambda radian = ", deltalambda)

            N1 = float(c / (math.sqrt(1 + e12 * (math.cos(phi1) ** 2))))
            N2 = float(c / (math.sqrt(1 + e12 * (math.cos(phi2) ** 2))))
            print("N1 = ", N1)
            print("N2 = ", N2)

            n1 = float(e12 * ((math.cos(phi1)) ** 2))
            n2 = float(e12 * ((math.cos(phi2)) ** 2))
            print("eta kare 1 = ", n1)
            print("eta kare 2 = ", n2)

            V1 = float(1 + math.sqrt(n1))
            V2 = float(1 + math.sqrt(n2))

            X = float((-math.sin(phi1)) * (N2 * math.cos(phi2) * math.cos(deltalambda) - N1 * (math.cos(phi1))) + (
                    (math.cos(phi1) / (1 + e12)) * (N2 * math.sin(phi2) - N1 * math.sin(phi1))))
            Y = float(N2 * math.cos(phi2) * math.sin(deltalambda))
            Z = float((math.cos(phi1)) * (N2 * (math.cos(phi2)) * (math.cos(deltalambda)) - N1 * (math.cos(phi1))) + (
                    (math.sin(phi1) / (1 + e12)) * (N2 * math.sin(phi2) - N1 * math.sin(phi1))))
            print("Ellipsoid Coordinates = ")
            print("X (m) = ", X, "\nY (m) = ", Y, "\nZ (m) = ", Z)

            k = float(math.sqrt((X ** 2) + (Y ** 2) + (Z ** 2)))
            print("k = ", k)
            # land coordinates
            XX = float(X + h2 * (math.cos(phi1)*math.sin(phi2) - math.sin(phi1)*math.cos(phi2)*math.cos(deltalambda)))
            YY = float(Y + (h2 * math.cos(phi2) * math.sin(deltalambda)))
            ZZ = float(Z - h1 + h2 * (math.sin(phi1)*math.sin(phi2)+math.cos(phi1)*math.cos(phi2)*math.cos(deltalambda)))
            print("Land Coordinates = ")
            print("X- (m) = ", XX, "\nY- (m) = ", YY, "\nZ- (m) = ", ZZ)

            R = 6371000
            SN = float(k + ((k ** 3) / ((R ** 2) * 24)))
            print("SN (normal section lenght) = ", SN)

            alfa1 = float(math.atan(Y / X))
            alfa2 = float(math.atan(YY / XX))
            aaa = float(((-1*n1)/(2*N1))*h2*(math.sin(2*alfa1)))
            print("Target Height Reduction (degree) = ", aaa)
            aaa = float(aaa*(180.0/math.pi))
            print("Target Height Reduction (degree) = ", aaa)

            input("The account has been successfully completed. ENTER.")

        elif soru == 4:
            print("TARGET HEIGHT REDUCTION")
            print("Enter the values in degrees.")
            print("Latitude= Phi")

            c = float(6399593.626)
            e12 = float(0.0067394968)
            Phii = float(input("Latitude (degree) = "))
            h = float(input("Height (m) = "))
            D= float(input("Direction Angle (degree) = "))

            Phii = float(Phii * (math.pi / 180.0))
            D = float(D * (math.pi / 180.0))

            Na = float(c/(math.sqrt(1+e12*(math.cos(Phii)**2))))
            print("N=", Na)

            etakare = float(e12*(math.cos(Phii)**2))
            print("Eta kare=", etakare)

            aaa = float(((-1*etakare)/(2*Na))*h*(math.sin(2*D)))
            print("Target Height Reduction (radian)=", aaa)
            aaa = float(math.degrees(aaa))
            print("Target Height Reduction (degree)=", aaa)

            input("The account has been successfully completed. ENTER.")

        elif soru == 5:
            print("Geographical Coordinate -> Geodetic Orthogonal Coordinate")
            input("The account has been successfully completed. ENTER.")


        elif soru == 6:
            print("Geodetic Orthogonal Coordinate -> Geographical Coordinate")
            input("The account has been successfully completed. ENTER.")


        elif soru == 7:
            print("Meridian Arc Length")
            input("The account has been successfully completed. ENTER.")


        elif soru == 8:
            print("Parallel Arc Length")
            input("The account has been successfully completed. ENTER.")


        elif soru == 9:
            print("Layout Area Calculation")
            input("The account has been successfully completed. ENTER.")


        elif soru == 10:
            print("Clariaut Equation")
            input("The account has been successfully completed. ENTER.")


        elif soru == 11:
            print("Geodesic Rriangle- Soldner")
            input("The account has been successfully completed. ENTER.")


        elif soru == 12:
            print("Geodesic Triangle- Legendre")
            input("The account has been successfully completed. ENTER.")


        elif soru == 13:
            print("Gauss 1st Basic Assignment")
            input("The account has been successfully completed. ENTER.")


        elif soru == 14:
            print("Gauss 2nd Basic Assignment")
            input("The account has been successfully completed. ENTER.")


        elif soru == 15:
            print("Schreiber 1st Basic Assignment")
            input("The account has been successfully completed. ENTER.")


        elif soru == 0:
            print("You are logging out. Have a nice day.")
            break

        else:
            input("You are lost in outer space.")

else:
    input("Wrong password. You can exit with enter.")