print("---Calcolo Piano Rientro Debito---")

debito_totale = 3300
risparmio_mensile = 150 
#Ipotizziamo che riesci a mettere via 150€ al mese

mesi_necessari = debito_totale / risparmio_mensile
anni_necessari = mesi_necessari / 12

print(f"Per ripagare
{debito_totale}€ risparmiando
{risparmio_mensile}€ al mese:")
print(f"Ci vorranno
{mesi_necessari} mesi.")
print(f"Ovvero circa
{anni_necessari:.1f} anni.")