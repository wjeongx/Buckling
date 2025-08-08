import math as mth
#from . clsbuckling import buckling_input

class column_buckling:
    def __init__(self, E, v, fy, lpil, A, Ixx, Iyy, Isv, Cwarp, NX, NY, SX, SY ):
        self.E = E
        self.v = v 
        self.fy = fy
        self.lpil = lpil
        self.A = A*1e-2
        self.Ixx = Ixx
        self.Iyy = Iyy
        self.Isv = Isv
        self.Cwarp = Cwarp
        self.NX = NX
        self.NY = NY
        self.SX = SX
        self.SY = SY

    def elastic_column_buckling_stress(self, k):

        fend = 1 / k**2
        SA = self.A

        Iweak = self.Ixx if self.Ixx <= self.Iyy else self.Iyy

        sig_EC = mth.pi**2 * self.E * fend * Iweak / (SA * self.lpil**2)

        return sig_EC * 1e-4
    
    def elastic_torsional_buckling_stress(self, k):

        G = self.E/(2*( 1 + self.v ))
        fend = 1 / k**2

        x0 = abs(self.NX - self.SX)
        y0 = abs(self.NY - self.SY)
        
        Ipol = self.Ixx + self.Iyy + self.A*(x0**2+y0**2)
        
        sig_ET = (G*self.Isv/Ipol) + mth.pi**2*pow(fend, self.E)* self.Cwarp /(Ipol*self.lpil**2) * 1e-4

        return sig_ET
    
    def elastic_torsional_column_buckling_stress(self, k):

        SA = self.A
        x0 = abs(self.NX - self.SX)
        y0 = abs(self.NY - self.SY)        
        Ipol = self.Ixx + self.Iyy + SA*(x0**2+y0**2)
        zeta = 1-(x0**2 + y0**2)*SA/Ipol

        sig_EC = self.elastic_column_buckling_stress(k)
        sig_ET = self.elastic_torsional_buckling_stress(k)
        sig_ETF = (1/(2*zeta))*((sig_EC + sig_ET) - mth.sqrt((sig_EC + sig_ET)**2-4*zeta*sig_EC*sig_ET))

        return sig_ETF
    
    def zeta(self):
        SA = self.A
        x0 = abs(self.NX - self.SX)
        y0 = abs(self.NY - self.SY)        
        Ipol = self.Ixx + self.Iyy + SA*(x0**2+y0**2)
        return_value = 1-(x0**2 + y0**2)*SA/Ipol

        return return_value
    
    def critical_buckling_stress(self, sigELA):
        
        sigCRI = sigELA if sigELA <= 0.5*self.fy else (1-self.fy/(4*sigELA))*self.fy

        return sigCRI



   
    class unstiffnd_buckling():
        __pi = 3.14159265358979
        E = 206000
        v = 0.3
        fy = 235
        
        def __init__(self, mat, fy, thk, span, space, sigx, sigy, tau):
            self.E, self.v = self.get_material_property(mat)
            self.fy = fy
            self.thk = thk
            self.span = span        # a, l
            self.space = space      # b, s
            self.alpha = span / space
            self.sigx = sigx
            self.sigy = sigy
            self.tau = tau
        
        def get_material_property(self, mat):
            E = {'steel': 206000, 'aluminum': 70500, 'stainless':194000 }
            v = {'steel': 0.3, 'aluminum': 0.33, 'stainless':0.29 }

            return E[mat], v[mat]
        
        def B_and_e0(self):
            if self.sigx >= 0 and self.sigy >= 0:
                B = 0.7-0.3*beta/alpha**2
                e0 = mth.pow(2/beta, 0.25)
            elif self.sigx < 0 and self.sigy < 0:
                B = 1.0
                e0 = 2.0
            
            return B, e0
                


        
    

    
