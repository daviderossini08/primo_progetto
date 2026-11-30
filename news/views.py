import datetime
from django.db.models import Q
from django.shortcuts import render
from .models import Articolo, Giornalista
# Create your views here.

def index(request):
    return render(request, "news/index.html")

"""
def home(request):
    
    a = ""
    g = ""

    for art in Articolo.objects.all():
        a += (art.titolo + "<br>")

    for gio in Giornalista.objects.all():
        g += (gio.nome + "<br>")
    response = "Articoli :< br>" + a + "<br>Giornalisti :< br>" + g

    return HttpResponse("<h1>" + response + "</h1>")
"""

"""
def home(request):
    a = []
    g = []
    for art in Articolo.objects.all():
        a.append(art.titolo)

    for gio in Giornalista.objects.all():
        g. append(gio.nome)

    response = str(a) + "<br>" + str(g)
    print(response)

    return HttpResponse("<h1>" + response + "</h1>")
"""

def home(request):
    articoli = Articolo.objects.all()
    giornalisti = Giornalista.objects.all()
    context = {"articoli": articoli, "giornalisti": giornalisti}
    print(context)
    return render(request, "news/homepage.html", context)

def articoloDetailView(request, pk):
    articolo = Articolo.objects.get(pk=pk)
    context = {"articolo": articolo}
    return render(request, "news/articolo_detail.html", context)

def lista_articoli(request, giornalista_id):
    articoli = Articolo.objects.filter(giornalista_id=giornalista_id)
    context = {
        'articoli': articoli
    }
    return render(request, "news/lista_articoli.html", context)

def queryBase(request):
    # 1. Tutti gli articoli scritti da giornalisti di un certo cognome
    articoli_cognome = Articolo.objects.filter(giornalista__cognome='Rossi')
    
    # 2. Totale articoli
    numero_totale_articoli = Articolo.objects.count()
    
    # 3. Contare il numero di articoli scritti da un giornalista specifico (ID 2)
    giornalista_2 = Giornalista.objects.get(id=2)
    numero_articoli_giornalista_2 = Articolo.objects.filter(giornalista=giornalista_2).count()
    
    # 4. Ordinare gli articoli per numero di visualizzazioni in ordine decrescente
    articoli_ordinati = Articolo.objects.order_by('-visualizzazioni')
    
    # 5. Tutti gli articoli che non hanno visualizzazioni
    articoli_senza_visualizzazioni = Articolo.objects.filter(visualizzazioni=0)
    
    # 6. Articolo più visualizzato
    articolo_piu_visualizzato = Articolo.objects.order_by('-visualizzazioni').first()
    
    # 7. Tutti i giornalisti nati dopo una certa data
    giornalisti_data = Giornalista.objects.filter(anno_di_nascita__gt=datetime.date(1990, 1, 1))
    
    # 8. Tutti gli articoli pubblicati in una data specifica
    articoli_del_giorno = Articolo.objects.filter(data=datetime.date(2023, 1, 1))
    
    # 9. Tutti gli articoli pubblicati in un intervallo di date
    articoli_periodo = Articolo.objects.filter(data__range=(datetime.date(2023, 1, 1), datetime.date(2023, 12, 31)))
    
    # 10. Gli articoli scritti da giornalisti nati prima del 1980
    giornalisti_nati = Giornalista.objects.filter(anno_di_nascita__lt=datetime.date(1980, 1, 1))
    articoli_giornalisti = Articolo.objects.filter(giornalista__in=giornalisti_nati)
    
    # 11. Il giornalista più giovane: data di nascita più recente
    giornalista_giovane = Giornalista.objects.exclude(anno_di_nascita__isnull=True).order_by('-anno_di_nascita').first()

    # 12. Il giornalista più anziano: data di nascita più lontana
    giornalista_anziano = Giornalista.objects.exclude(anno_di_nascita__isnull=True).order_by('anno_di_nascita').first()
    
    # 13. Gli ultimi 5 articoli pubblicati
    ultimi = Articolo.objects.order_by('-data')[:5]
    
    # 14. Tutti gli articoli con un certo numero minimo di visualizzazioni
    articoli_minime_visualizzazioni = Articolo.objects.filter(visualizzazioni__gte=100)
    
    # 15. Tutti gli articoli che contengono una certa parola nel titolo
    articoli_parola = Articolo.objects.filter(titolo__icontains='importante')

    # 16. Articoli pubblicati in un mese di un anno specifico
    articoli_mese_anno = Articolo.objects.filter(data__month=1, data__year=2023)

    # 17. Giornalisti con almeno un articolo con più di 100 visualizzazioni
    giornalisti_con_articoli_popolari = Giornalista.objects.filter(
        articoli__visualizzazioni__gte=100
    ).distinct()

    # 18. Seleziona tutti gli articoli scritti da giornalisti nati dopo il 01/01/1999 E (AND) con almeno 50 visualizzazioni
    data = datetime.date(1999, 1, 1)
    visualizzazioni = 50
    articoli_con_and = Articolo.objects.filter(
        giornalista__anno_di_nascita__gt=data,
        visualizzazioni__gte=visualizzazioni
    )

    # 19. Seleziona tutti gli articoli scritti da giornalisti nati dopo il 01/01/1999 OPPURE (OR) con al massimo 50 visualizzazioni (<= 50)
    articoli_con_or = Articolo.objects.filter(
        Q(giornalista__anno_di_nascita__gt=data) |
        Q(visualizzazioni__lte=visualizzazioni)
    )

    # 20. Seleziona tutti gli articoli NON scritti da giornalisti nati prima del 01/01/1999
    # Il metodo exclude() scarta dal risultato tutti gli oggetti che soddisfano la condizione indicata
    # (equivale a usare ~Q(...), restituendo quindi gli articoli dei giornalisti nati dal 01/01/1999 in poi)
    articoli_con_not = Articolo.objects.exclude(
        giornalista__anno_di_nascita__lt=data
    )

    # Creare il dizionario context
    context = {
        'articoli_cognome': articoli_cognome,
        'numero_totale_articoli': numero_totale_articoli,
        'giornalista_2': giornalista_2,
        'numero_articoli_giornalista_2': numero_articoli_giornalista_2,
        'articoli_ordinati': articoli_ordinati,
        'articoli_senza_visualizzazioni': articoli_senza_visualizzazioni,
        'articolo_piu_visualizzato': articolo_piu_visualizzato,
        'giornalisti_data': giornalisti_data,
        'articoli_del_giorno': articoli_del_giorno,
        'articoli_periodo': articoli_periodo,
        'articoli_giornalisti': articoli_giornalisti,
        'giornalista_giovane': giornalista_giovane,
        'giornalista_anziano': giornalista_anziano,
        'ultimi': ultimi,
        'articoli_minime_visualizzazioni': articoli_minime_visualizzazioni,
        'articoli_parola': articoli_parola,
        'articoli_mese_anno': articoli_mese_anno,
        'giornalisti_con_articoli_popolari': giornalisti_con_articoli_popolari,
        'articoli_con_and': articoli_con_and,
        'articoli_con_or': articoli_con_or,
        'articoli_con_not': articoli_con_not,
    }

    return render(request, 'news/query.html', context)