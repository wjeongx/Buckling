# DNV.py
# DNV-RP-C201 (2010)
# DNV-RP-C201 (2023) - Dveloped by JEONG, woo-yeol in KOMS 4-21-2024
import math as mth

# from Bucklingpy import clsBuckling

class unstiffened_panel:
	def __init__(self, fy, thk, span, space, sigx, sigy, tau):
		# super().__init__(mat)
		self.E = 206000
		self.gm = 1.15
		self.fy = fy
		self.thk = thk
		self.span = span
		self.space = space
		self.sigx = sigx
		self.sigy = sigy
		self.tau = tau
	
# 4.5  Buckling of unstiffened biaxially loaded plates with shear

	def evaluation(self):
		
		sigx_rd = self.design_buckling_resistance_sigx_rd()
		sigy_rd = self.design_buckling_resistance_sigy_rd(0.0)
		tau_rd = self.design_buckling_resistance_tau_rd()

		ucx = self.sigx/sigx_rd
		ucy = self.sigy/sigy_rd
		uct = self.tau/tau_rd

		s = self.space
		thk = self.thk

# 선급 규정에는 sigx_rd >= 0, sigy_rd >= 0 (Positive)일 때 압축으로 정의하고 있으나 FEM 해석결과는 Negative 일 때 압축임

		if sigx_rd <= 0. and sigy_rd <= 0.:
			ci = 1- s/(120*thk) if s/thk <= 120. else 0
		else:
			ci = 1.0

			
			uc = ucx**2 + ucy**2 - ci*ucx*ucy + uct**2
		
		return uc

# 4.2  Buckling of unstiffened plates under longitudinally uniform compression
	def design_buckling_resistance_sigx_rd(self):
		gm = self.gm
		fy = self.fy

		Cx = self.coefficient_Cx()

		print(f'gm ={gm}')
		sigx_rd = Cx*fy/gm
		
		return sigx_rd

	def coefficient_Cx(self):

		E = self.E
		s = self.space
		t = self.thk
		fy = self.fy

		# Lp : plate slenderness

		LP = 0.525 * ( s / t) * mth.sqrt(fy / E)

		Cx = 1.0 if LP <= 0.673 else (LP-0.22)/mth.pow(LP, 2)

		return Cx
	


# 	4.3  Buckling of unstiffened plates with transverse compression 	
#	PSd : design hydrostatic pressure, design lateral pressure
	
	def design_buckling_resistance_sigy_rd(self, Psd):
		
		E = self.E
		fy = self.fy		
		thk = self.thk
		l = self.span

		k = self.kapa()

		s = self.space
		thk = self.thk
		ha = max(0.05*s/thk - 0.75, 0.0)

		kp = 1.0 if Psd <= 2*mth.pow(thk/s,2)*fy else 1.0 - ha*(Psd/fy - 2*pow(thk/s,2))
		
		sigy_r = ((1.3 * thk) / l * mth.sqrt(E / fy) + k * (1 - (1.3 * thk / l) * mth.sqrt(E / fy))) * fy * kp

		gm = self.gm

		sigy_rd = sigy_r/gm

		return sigy_rd
	
	def kapa(self):
		E = self.E
		fy = self.fy
		s = self.space
		thk = self.thk

		Lc = 1.1 * (s / thk) * mth.sqrt(fy / E)

		mu = 0.21*(Lc-0.2)

		if Lc <= 0.2:
			k = 1.0
		elif Lc > 0.2 and Lc < 2.0:
			k = 1 / (2 * mth.pow(Lc,2)) * (1 + mu + mth.pow(Lc,2) - mth.sqrt(pow(1 + mu + pow(Lc,2), 2) - 4 * pow(Lc,2)))
		else:
			k = 1 / (2 * mth.pow(Lc,2)) + 0.07
			
		return k	

# 4.4  Buckling of unstiffened plate with shear
	def design_buckling_resistance_tau_rd(self):
		gm = self.gm
		fy = self.fy
		ty = fy/mth.sqrt(3)
		

		Ct = self.coefficient_Ct()
		
		tRd = Ct/gm * ty
			
		return tRd

	def coefficient_Ct(self):
		
		E = self.E
		fy = self.fy
		s = self.space
		l = self.span
		thk = self.thk
		

		if l >= s:
			kl = 5.34 + 4 *pow(s/l,2)
		else:
			kl = 5.34*pow(s/l,2) + 4
		
		Lw = 0.795 * (s / thk) * mth.sqrt(fy / (E*kl))
		
		if Lw <= 0.8:
			Ct = 1.0
		elif Lw > 0.8 and Lw <= 1.2:
			Ct = 1.0-0.625*(Lw - 0.8)
		else:
			Ct = 0.9/Lw
		
		return Ct
