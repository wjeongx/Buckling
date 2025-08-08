# abs_bus.py
# REQUIREMENTS FOR BUCKLING AND ULTIMATE STRENGTH ASSESSMENT FOR OFFSHORE STRUCTURES, JANUARY 2018
# Guide for BUCKLING AND ULTIMATE STRENGTH ASSESSMENT FOR OFFSHORE STRUCTURES (LRFD VERSION), july 2016

import math as mth
# from Bucklingpy import clsBuckling

class plate_pnels: # 3 plate panels - Buckling State Limit, for unstiffened panel
	kapa = 1.0

	def __init__(self, mat, fy, thk, span, space, sxx, syy, txy, C1, C2, eta):
		self.E, self.v, self.Pr = self.get_material_property(mat)
		self.fy = fy
		self.thk = thk
		self.span = span
		self.space = space
		self.sxx = sxx
		self.syy = syy
		self.txy = txy

		self.C1 = C1
		self.C2 = C2
		self.eta = eta

	def get_material_property(self, mat):
		E = {'steel': 206000, 'aluminum': 70500, 'stainless':194000 }
		v = {'steel': 0.3, 'aluminum': 0.33, 'stainless':0.29 }
		Pr = {'steel': 0.6, 'aluminum': 0.6, 'stainless':0.6 }

		return E[mat], v[mat], Pr[mat]

	#	3.1  Buckling State Limit	
	def evaluation(self):
		f0 = self.fy
		kapa = plate_pnels.kapa
		ksx = self.boudary_dependent_constant_ksx()
		ksy = self.boudary_dependent_constant_ksy()
		
		alpha = self.span/self.space
		
		ksx = self.boudary_dependent_constant_ksx()
		ksy = self.boudary_dependent_constant_ksy()
		kst = (4.0*(1/alpha)**2+ 5.34)*self.C1
		
		sigcx = self.critical_buckling_stress(ksx, f0)
		sigcy = self.critical_buckling_stress(ksy, f0)
		tauc = self.critical_buckling_stress(kst, f0/mth.sqrt(3))

		eta = self.eta
		ucx = self.sxx/(eta*sigcx)
		ucy = self.syy/(eta*sigcy)
		uct = self.txy/(eta*tauc)

		uc = ucx**2 + ucy**2 + uct**2

		return uc

# 3.1.1  Critical Buckling Stress for Edge Shear
# 3.1.2 Critical Buckling Stress for Uniaxial Compression and In-plane Bending
	def critical_buckling_stress(self, ks, sig0):

		sigE = self.euler_buckling_stress(ks)

		Pr = self.Pr

		sigC = sigE if sigE <= self.Pr*sig0 else sig0 *(1-self.Pr*(1-self.Pr)*(sig0/sigE))

		return sigC

#============================================================

	def euler_buckling_stress(self, ks):
		
		sigE = ks*mth.pi**2*self.E/(12*(1-self.v**2))*(self.thk/self.space)**2

		return sigE


# For loading applied along the short edge of the plating (long plate)
	def boudary_dependent_constant_ksx(self):
		kapa = plate_pnels.kapa

		if kapa >= 0 and kapa <= 1:
			ksx = self.C1*(8.4 /(kapa + 1.1))
		elif kapa >= -1 and kapa < 0:
			ksx = self.C1*(7.6 - 6.4*kapa + 10*pow(kapa,2))

		return ksx

# For loading applied along the long edge of the plating (wide plate)
	def boudary_dependent_constant_ksy(self):
		kapa = plate_pnels.kapa

		alpha = self.span/self.space

		if kapa < 1/3 and kapa >= 1 and kapa <= 2:
			ksy = self.C2 * (1.0875*pow(1+1/pow(alpha,2),2)-18/pow(alpha, 2)*(1+kapa)+24/pow(alpha, 3))
		elif kapa < 1/3 and alpha > 2:
			ksy = self.C2 * (1.0875*pow(1+1/pow(alpha,2),2)-9/pow(alpha, 2)*(1+kapa)+12/pow(alpha, 3))
		elif kapa >= 1/3:
			ksy = self.C2 * (pow(1+1/pow(alpha,2),2)*(1.675 - 0.675*kapa))
			
		return ksy
# 3.3
	def ultimate_strength_check(self):
		f0 = self.fy

		sUx = self.ultimate_critical_stress_ux()
		sUy = self.ultimate_critical_stress_uy()
		sUt = self.ultimate_critical_stress_ut()

		Rx = self.sxx/sUx
		Ry = self.syy/sUy
		Rt = self.txy/sUt
		beta = (self.space/self.thk)*mth.sqrt(f0/self.E)
		psi = 1.0 - beta / 2

		# print(f'psi = {psi}')

		uc = (Rx/self.eta)**2 - psi*(Rx/self.eta)*(Ry/self.eta) + (Ry/self.eta)**2 + (Rt/self.eta)**2
		# print(f'(Rx/self.eta)**2 = {(Rx/self.eta)**2}')
		# print(f'psi*(Rx/self.eta)*(Ry/self.eta) = {psi*(Rx/self.eta)*(Ry/self.eta)}')
		# print(f'(Rt/self.eta)**2 = {(Rt/self.eta)**2}')
		return uc

	def Coefficient_Cx(self):
		f0 = self.fy
		beta = (self.space/self.thk)*mth.sqrt(f0/self.E)
		Cx = 2/beta - 1/beta**2 if beta > 1 else 1.0
		return Cx
	
	def Coefficient_Cy(self):
		f0 = self.fy
		Cx = self.Coefficient_Cx()
		alpha = self.span/self.space
		alpha2 = 1/alpha
		beta = (self.space/self.thk)*mth.sqrt(f0/self.E)
		Cy = Cx*alpha2 + 0.1*(1-alpha2)*(1+1/beta**2)**2
		return min(Cy, 1.0)
	
	def ultimate_critical_stress_ux(self):
		f0 = self.fy
		ksx = self.boudary_dependent_constant_ksx()
		sCx = self.critical_buckling_stress(ksx, f0)
		Cx = self.Coefficient_Cx()
		sUx = max(Cx*f0, sCx)
		return sUx

	def ultimate_critical_stress_uy(self):
		f0 = self.fy
		ksy = self.boudary_dependent_constant_ksy()
		sCy = self.critical_buckling_stress(ksy, f0)
		Cy = self.Coefficient_Cy()
		sUy = max(Cy*f0, sCy)
		return sUy
	
	def ultimate_critical_stress_ut(self):
		f0 = self.fy
		alpha = self.span/self.space
		kst = (4.0*(1/alpha)**2+ 5.34)*self.C1
		tauC = self.critical_buckling_stress(kst, f0/mth.sqrt(3))
		sUt = max(tauC+(0.5*(f0 - mth.sqrt(3)*tauC))/mth.sqrt(1+alpha+alpha**2), tauC)
		return sUt

class column_buckling:
	def __init__(self, E, v, fy, lpil, A, Ixx, Iyy, Isv, Cwarp, NX, NY, SX, SY ):
		self.E = E
		self.v = v 
		self.fy = fy
		self.lpil = lpil
		self.A = A
		self.Ixx = Ixx
		self.Iyy = Iyy
		self.Isv = Isv
		self.Cwarp = Cwarp
		self.NX = NX
		self.NY = NY
		self.SX = SX
		self.SY = SY
	# 3.3 Axial Compression
	def evaluate_unity_check(self, sigA):
		uc = sigA/(eta1*sigCA)

	def critical_buckling_stress(self):
		pass

	# def elastic_buckling_stress(self, gamma_minor):
	# 	K = self.Isv
	# 	A = self.A
	# 	E = self.E
	# 	gamma_minor = self.
	# 	# gamma_minor : radius of gyration
	# 	# ideal tortional buckling stress
	# 	E*K/2.6*I0)



	
	
	

