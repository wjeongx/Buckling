import math as mth

class section_property:
    def __init__(self, sec_type, *args):
        self.sec_type = sec_type
        if sec_type == 1:
            self.dwt = float(args[0])
            self.bf = float(args[1])
            self.tw = float(args[2])
            self.tf = float(args[3])
        elif sec_type == 2:
            self.dwt = float(args[0])
            self.bf = float(args[1])
            self.tw = float(args[2])
            self.tf = float(args[3])
        elif sec_type == 3:
            self.dwt = float(args[0])
            self.bfu = float(args[1])
            self.tw = float(args[2])
            self.tf = float(args[3])
        elif sec_type == 4:
            self.b = float(args[0])
            self.t = float(args[1])
        elif sec_type == 5:
            self.h = float(args[0])
            self.b = float(args[1])
            self.tw = float(args[2])
            self.tf = float(args[3])
        elif sec_type == 6:
            self.dwt = float(args[0])
            self.bf1 = float(args[1])
            self.bf2 = float(args[2])
            self.bf3 = float(args[3])
            self.tw = float(args[4])
            self.tf1 = float(args[5])
            self.tf2 = float(args[6])
            self.tf3 = float(args[7])
        elif sec_type == 7:
            self.r = float(args[0])
            self.t = float(args[1])
        elif sec_type == 8:
            self.r = float(args[0])
        elif sec_type == 9:
            self.dw = float(args[0])
            self.b = float(args[1])
            self.tw1 = float(args[2])
            self.tw2 = float(args[3])
            self.tb = float(args[4])
            self.tt = float(args[5])
        elif sec_type == 10:
            self.SA = float(args[0])
            self.Ixx = float(args[1])
            self.Iyy = float(args[2])
            self.Isv = float(args[3])
            self.Cwarp = float(args[4])
            self.NX = float(args[5])
            self.NY = float(args[6])
            self.SCX = float(args[7])
            self.SCY = float(args[8])


    def  Sectional_Area(self):
        if self.sec_type == 1:
            A1 = (self.dwt - self.tf)*self.tw
            A2 = (self.bf*self.tf) * 2
            SA = A1 + A2
        elif self.sec_type ==2:
            A1 = (self.dwt - self.tf/2)*self.tw
            A2 = (self.bf*self.tf)
            SA = A1 + A2
        elif self.sec_type == 3:
            A1 = (self.dwt - self.tf/2)*self.tw
            A2 = (self.bfu + self.tw)*self.tf
            SA = A1 + A1 + A2
        elif self.sec_type == 4:
            A1 = self.b * self.t
            A2 = (self.b-self.t) * self.t
            SA = A1 + A2
        elif self.sec_type ==5:
            A1 = (self.h-self.tf)*self.tw
            A2 = (self.b * self.tf)*2
            SA = A1 + A2

        elif self.sec_type == 6:
            A1 = (self.dwt - self.tf1/2 - self.tf3/2)*self.tw
            A2 = (self.bf1-self.tf2)*self.tf1
            A3 = (self.bf2*self.tf2)*2
            A4 = (self.bf3*self.tf3)
            SA = A1 + A2 + A3 + A4
        
        elif self.sec_type == 7:
            OR = self.r + self.t
            IR = self.r
            SA = (OR**2 - IR**2) * mth.pi

        elif self.sec_type == 8:
            SA = self.r**2 * mth.pi

        elif self.sec_type ==9:
            A1 = (self.dw - self.tb/2 - self.tt/2)*self.tw1
            A1 = (self.dw - self.tb/2 - self.tt/2)*self.tw2
            A3 = self.b*self.tw1
            A4 = self.b*self.tw2
            SA = A1 + A2 + A3 + A4

        elif self.sec_type == 10:
            SA = self.SA

        return SA
    
    def Sectional_NA(self):
        if self.sec_type == 1:
            NX = 0.0
            NY = (self.dwt + self.tf)/2

        elif self.sec_type ==2:
            NX = 0.0

            A1 = (self.dwt - self.tf/2)*self.tw
            A1NY = (self.dwt - self.tf/2) /2 + self.tf

            A2 = (self.bf*self.tf)            
            A2NY = self.tf/2
            
            NY = (A1NY + A2NY)/(A1+A2)

        elif self.sec_type == 3:    # 수정
            NX = 0.0

            A1 = (self.dwt - self.tf/2)*self.tw
            A1NY = 0

            A2 = (self.bfu + self.tw)*self.tf
            A2NY =0
            
            NY = (A1NAY + A2NAY) / (A1+A2)

        elif self.sec_type == 4:    #수정
            A1 = self.b * self.t
            A1NX = 0
            A1NY = 0

            A2 = (self.b-self.t) * self.t
            A2NX = 0
            A2NY = 0

            NX = (A1NX + A2NX) / (A1+A2)
            NY = (A1NY + A2NY) / (A1+A2)

        elif self.sec_type == 5:
            NX = 0.0
            A1 = (self.h-self.tf)*self.tw
            A2 = (self.b * self.tf)*2


        elif self.sec_type == 6:
            NX = 0.0
            A1 = (self.dwt - self.tf1/2 - self.tf3/2)*self.tw
            A2 = (self.bf1-self.tf2)*self.tf1
            A3 = (self.bf2*self.tf2)*2
            A4 = (self.bf3*self.tf3)
            SA = A1 + A2 + A3 + A4
        
        elif self.sec_type == 7:
            NX = 0.0
            OR = self.r + self.t
            IR = self.r
            SA = (OR**2 - IR**2) * mth.pi

        elif self.sec_type == 8:
            NX = 0.0
            SA = self.r**2 * mth.pi

        elif self.sec_type ==9:
            A1 = (self.dw - self.tb/2 - self.tt/2)*self.tw1
            A1 = (self.dw - self.tb/2 - self.tt/2)*self.tw2
            A3 = self.b*self.tw1
            A3 = self.b*self.tw2
            SA = A1 + A2 + A3 + A4

        elif self.sec_type == 10:
            NX = self.NX
            NY = self.NY


        return NX, NY

        
    # Warping Coefficient unit : mm^6
    def Sectorial_inertia_moment(self):
        if self.sec_type == 1:
            Cwarp = mth.pow(self.dwt, 2) * mth.pow(self.bf, 3) * self.tf / 24

        elif self.sec_type ==2:
            Cwarp = (mth.pow(self.bf, 3) * mth.pow(self.tf, 3)+4*mth.pow(self.dwt, 3) * mth.pow(self.tw, 3)) / 144

        elif self.sec_type == 3:
            # Cwarp Check
            Cwarp = (mth.pow(self.bf, 3) * mth.pow(self.tf, 3)+4*mth.pow(self.dwt, 3) * mth.pow(self.tw, 3)) / 144

        elif self.sec_type == 4:
            Cwarp = 0.0

        elif self.sec_type ==5:
            # Cwarp Check
            Cwarp = (mth.pow(self.bf, 3) * mth.pow(self.tf, 3)+4*mth.pow(self.dwt, 3) * mth.pow(self.tw, 3)) / 144

        elif self.sec_type == 6:
            # Cwarp Check
            Cwarp = (mth.pow(self.bf, 3) * mth.pow(self.tf, 3)+4*mth.pow(self.dwt, 3) * mth.pow(self.tw, 3)) / 144
        
        elif self.sec_type == 7:
            Cwarp = 0.0

        elif self.sec_type == 8:
            Cwarp = 0.0

        elif self.sec_type ==9:
            Cwarp = 0.0

        elif self.sec_type == 10:
            Cwarp = self.Cwarp

        return Cwarp
            
    def Venants_inertia_moment(self):
        
        # if self.sec_type == 1:
        #     t = self.t1
        #     R = (self.OD - 2 * self.t1) / 2
        #     Isv = 2 * mth.pi * mth.pow(R, 3) * self.t1
        #     Isv = Isv * 1e-4

        # elif self.sec_type == 2:
        #     dw = self.H - self.t2
        #     bf = self.B - self.t1
        #     Isv = 4 * mth.pow(dw, 2) * mth.pow(bf, 2) / (2 * dw / self.t1 + 2 * bf / self.t2)
        #     Isv = Isv * 1e-4

        # elif self.sec_type == 3:
        #     dwt = self.H - self.t2
        #     Isv = (2 * self.B * mth.pow(self.t2, 3) + dwt * mth.pow(self.t1, 3))/3
        #     Isv = Isv * 1e-4
        # elif self.sec_type == 4:
        #     Isv = self.Isv
                 
        if self.sec_type == 1:
            Isv = mth.pow(self.dwt, 2) * mth.pow(self.bf, 3) * self.tf / 24

        elif self.sec_type ==2:
            Isv = (mth.pow(self.bf, 3) * mth.pow(self.tf, 3)+4*mth.pow(self.dwt, 3) * mth.pow(self.tw, 3)) / 144

        elif self.sec_type == 3:
            # Cwarp Check
            Isv = (mth.pow(self.bf, 3) * mth.pow(self.tf, 3)+4*mth.pow(self.dwt, 3) * mth.pow(self.tw, 3)) / 144

        elif self.sec_type == 4:
            Isv = 0.0

        elif self.sec_type ==5:
            # Cwarp Check
            Isv = (mth.pow(self.bf, 3) * mth.pow(self.tf, 3)+4*mth.pow(self.dwt, 3) * mth.pow(self.tw, 3)) / 144

        elif self.sec_type == 6:
            # Cwarp Check
            Isv = (mth.pow(self.bf, 3) * mth.pow(self.tf, 3)+4*mth.pow(self.dwt, 3) * mth.pow(self.tw, 3)) / 144
        
        elif self.sec_type == 7:
            Isv = 0.0

        elif self.sec_type == 8:
            Isv = 0.0

        elif self.sec_type ==9:
            Isv = 0.0

        elif self.sec_type == 10:
            Isv = self.Isv

        return Isv
    

#     def INERTIA_IXX(self):
#         if self.sec_type == 1:
# #            OD = self.OD
#             InD = self.OD - 2 * self.t1            
#             IXX = mth.pi * mth.pow(self.OD, 4) / 64 - mth.pi * mth.pow(InD, 4) / 64
#             IXX = IXX * 1E-4
#         elif self.sec_type == 2:
#             IXX = self.B * mth.pow(self.H, 3) / 12 - (self.B - 2 * self.t1) * mth.pow(self.H - 2 * self.t2, 3) / 12
#             IXX = IXX * 1E-4
#         elif self.sec_type == 3:
#             IXX = self.B * mth.pow(self.H, 3) / 12 - 2 * (((self.B - self.t1) / 2) * mth.pow(self.H - 2 * self.t2, 3)) / 12
#             IXX = IXX * 1E-4
#         elif self.sec_type == 4:
#             IXX = self.Ixx
        
#         return IXX
        

#     def INERTIA_IYY(self):
#             if self.sec_type == 1:
#                 OD = self.OD
#                 ID = self.OD - 2 * self.t1
                
#                 IYY = mth.pi * mth.pow(OD, 4) / 64 - mth.pi * mth.pow(ID, 4) / 64
#                 IYY = IYY * 1E-4

#             elif self.sec_type == 2:
#                 IYY = (mth.pow(self.B, 3) * self.H - mth.pow(self.B - 2 * self.t1, 3) * (self.H - 2 * self.t2)) / 12
#                 IYY = IYY * 1E-4

#             elif self.sec_type == 3:
#                 IYY = (2 * mth.pow(self.B, 3) * self.t2 + (self.H - 2 * self.t2) * mth.pow(self.t1, 3)) / 12
#                 IYY = IYY * 1E-4

#             elif self.sec_type == 4:
#                 IYY = self.Iyy

#             return IYY
        


        

        

#     def INERTIA_POLAR( self):
        
#         SA = self.Sectional_Area() 
#         IXX = self.INERTIA_IXX()
#         IYY = self.INERTIA_IYY()

#         x0 = abs(self.NX - self.SCX)
#         y0 = abs(self.NY - self.SCY)
 
#         IPOL = IXX + IYY + SA * ( mth.pow(x0,2) + mth.pow(y0,2))

#         return IPOL
    
#     def gyration_radius(self):
        
#         SA = self.Sectional_Area()*1E-2
#         IXX = self.INERTIA_IXX()
#         IYY = self.INERTIA_IYY()

#         if IXX <= IYY:
#             K = mth.sqrt(IXX / SA)
#         else: # IXX > IYY
#             K = mth.sqrt(IYY / SA)

#         K = mth.sqrt(IXX / SA) if IXX <= IYY else mth.sqrt(IYY / SA)

#         return K