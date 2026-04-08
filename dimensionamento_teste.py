#===================================================================DIMENSIONAMENTO SERAPH===================================================================
#LISTA DE VARIÁVEIS:
mi_estatico_aco_roda=0.7 #usando com o referência o solo da area de aço(não polido)
mi_estatico_aco_alum=0.4
mi_dinamico_aco_roda=0.6
mi_dinamico_aco_alum=0.35
m=5.4
g=9.81
ac=1.3
coef_resist_rotac_borracha=0.02
kt=0.0112
raio_roda=0.05
raio_eixo=0.01
z_o_cm=0.0075 #Distância vertical do apoio das orelhas até o CM
z_r_cm=0.007425 #Distância vertical do centro das rodas até o CM
razao_ocm_rcm= z_o_cm/z_r_cm 

#1.FORÇAS ESTÁTCAS

#1.1. força peso em cada ponto de apoio
Peso_roda_estatica=razao_ocm_rcm*m*g/(2+2*razao_ocm_rcm) #Força peso da quantidade de massa que cada roda sustenta
Peso_orelha_estatica=m*g/(2+2*razao_ocm_rcm) #Força peso da quantidade de massa que cada ponto de contato da orelha com o solo sustenta
print("\nPeso em cada roda: {:.4f} [kgf]\nPeso em cada ponto de apoio das orelhas: {:.4f} [kgf]".format(Peso_roda_estatica, Peso_orelha_estatica))

#1.2. força de atrito estático em cada ponto de apoio
F_at_st_roda=mi_estatico_aco_roda*Peso_roda_estatica
F_at_st_orelha=mi_estatico_aco_alum*Peso_orelha_estatica


#2.DIMENSIONAMENTO PARA SAÍDA DA INERCIA (Vencendo atrito ESTÁTICO):

#2.1. FORÇA E TORQUE DE RODA
F_ma= m*ac #FORÇA TOTAL DE MOVIMENTO (SEGUNDA LEI DE NEWTON)
F_resist_rotacao= (coef_resist_rotac_borracha*m*g*razao_ocm_rcm)/(1+razao_ocm_rcm)
F_roda=0.5*F_ma+F_at_st_orelha+F_resist_rotacao

if (F_roda) > F_at_st_roda: #CONTABILIZANDO UM ERRO DE 10%
    print("\nForça de roda solicitada é maior do que a força de atrito máxima disponível\nForça excedente: {:.4f} [N]".format(F_roda-F_at_st_roda))
else:
    T_roda= F_roda*raio_roda

    print("\nForça de Roda: {:.4f} ({:.2f}%)[N]\n(Força restante: {:.4f} [N]) \nTorque de Roda: {:.4f} [N*m]\n".format(F_roda,(100*F_roda)/F_at_st_roda, F_at_st_roda-F_roda, T_roda))

    #TORQUE DE EIXO E CORRENTE/MOTOR
    t_eixo=T_roda*(raio_eixo/raio_roda)
    I_motor=t_eixo/kt

    print("\nTorque de eixo (motor): {:.4f} [N*m]\nCorrente/motor: {:.4f} [A]\n".format(t_eixo, I_motor))

