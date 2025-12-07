# Explicații despre Caracteristicile Audio

## Spectral Centroid (Centroidul Spectral) - Strălucirea

### Ce înseamnă "Strălucirea" în Audio?

**Strălucirea** (brightness) este o calitate perceptuală care descrie cât de "luminos" sau "întunecat" sună un semnal audio:
- **Sunete strălucitoare**: frecvențe înalte dominante (ex: talgere, clopote, note înalte de vioară, pian strălucitor)
- **Sunete întunecate**: frecvențe joase dominante (ex: bas, violoncel, tubă, sunete înăbușite)

### Cum Măsoară Spectral Centroid Strălucirea

**Spectral centroid** este frecvența medie ponderată a spectrului audio. Indică unde este concentrată energia în spectrul de frecvențe:

```
Spectral Centroid = Σ(frecvență × magnitudine) / Σ(magnitudine)
```

- **Centroid mai mare** → sunet mai strălucitor (energie în frecvențe înalte)
- **Centroid mai mic** → sunet mai întunecat (energie în frecvențe joase)

### Exemple de Valori

- **Tobe de bas**: ~100-300 Hz (întunecat)
- **Voce umană**: ~500-2000 Hz (gama medie)
- **Talgere**: ~3000-8000 Hz (foarte strălucitor)
- **Note înalte de vioară**: ~2000-5000 Hz (strălucitor)

### De ce este Util pentru Compararea Audio

1. **Timbrul**: distinge între instrumente (ex: chitară strălucitoare vs. întunecată)
2. **Starea de spirit**: strălucitor = energic; întunecat = calm/melancolic
3. **Identificarea instrumentelor**: ajută la identificarea instrumentelor similare
4. **Calitatea audio**: poate indica filtrare sau procesare

### În Codul Tău

```python
spectral_centroids = librosa.feature.spectral_centroid(y=y, sr=sr)
features['spectral_centroid'] = np.mean(spectral_centroids)
```

Aceasta calculează centroidul în timp și îl mediază, oferind o valoare unică care reprezintă strălucirea generală a fișierului audio.

Când comparăm două fișiere:
- **Centroizi spectrali similari** → strălucire similară
- **Centroizi spectrali diferiți** → strălucire diferită (unul mai strălucitor/întunecat decât celălalt)

---

## Zero Crossing Rate (Rata de Trecere prin Zero) - ZCR

### Ce este Zero Crossing Rate?

**Zero Crossing Rate (ZCR)** este numărul de ori pe secundă când semnalul audio trece prin valoarea zero (schimbă semnul de la pozitiv la negativ sau invers).

### Cum Funcționează

Semnalul audio este o undă care oscilează deasupra și sub linia zero. ZCR numără câte treceri prin zero apar într-un interval de timp:

```
ZCR = (număr de treceri prin zero) / (durata intervalului)
```

### Ce Măsoară ZCR?

1. **Ritmul și Timbrul**:
   - **ZCR mare** → semnal rapid oscilant (ex: talgere, zgomot alb, voci agitate)
   - **ZCR mic** → semnal lent oscilant (ex: bas, note lungi de instrumente)

2. **Distincția între Voce și Muzică**:
   - **Voce umană**: ZCR moderat (variază cu vorbirea)
   - **Muzică instrumentală**: ZCR variabil în funcție de instrumente
   - **Zgomot**: ZCR foarte mare (oscilații rapide aleatorii)

3. **Identificarea Instrumentelor**:
   - **Instrumente cu coarde (vioară, chitară)**: ZCR moderat
   - **Instrumente de suflat (trompetă, saxofon)**: ZCR variabil
   - **Percuție (tobe, talgere)**: ZCR mare

### Exemple de Valori ZCR

- **Bass profund**: ~0-5 treceri/secundă (foarte mic)
- **Voce umană**: ~10-50 treceri/secundă (moderat)
- **Chitară acustică**: ~20-100 treceri/secundă (moderat-mare)
- **Talgere**: ~100-500 treceri/secundă (foarte mare)
- **Zgomot alb**: ~1000+ treceri/secundă (extrem de mare)

### De ce este Util pentru Compararea Audio

1. **Caracterizarea Ritmului**: 
   - Ajută la identificarea pieselor cu ritmuri similare
   - Distinge între muzică lentă și rapidă

2. **Identificarea Timbrului**:
   - Instrumente diferite au ZCR-uri caracteristice
   - Ajută la clasificarea tipului de sunet

3. **Detectarea Vocei**:
   - ZCR poate ajuta la identificarea secțiunilor cu voce
   - Distinge între secțiuni instrumentale și vocale

4. **Detectarea Zgomotului**:
   - ZCR foarte mare poate indica zgomot sau artefacte
   - Ajută la evaluarea calității audio

### În Codul Tău

```python
zcr = librosa.feature.zero_crossing_rate(y)
features['zcr'] = np.mean(zcr)
```

Aceasta calculează ZCR pentru fiecare frame (cadru) audio și apoi mediază valorile, oferind o valoare unică care reprezintă rata medie de trecere prin zero a întregului fișier.

Când comparăm două fișiere:
- **ZCR-uri similare** → ritmuri/timbre similare
- **ZCR-uri diferite** → unul este mai rapid/agitat sau are un timbru diferit

### Relația cu Alte Caracteristici

- **ZCR + Spectral Centroid**: ZCR măsoară rapiditatea oscilațiilor, iar Spectral Centroid măsoară frecvența dominantă. Împreună, oferă o imagine completă a caracteristicilor audio.
- **ZCR + Tempo**: ZCR poate confirma sau completa informațiile despre tempo (ritm).

---

## Concluzie

Ambele caracteristici (Spectral Centroid și Zero Crossing Rate) sunt esențiale pentru:
- **Compararea audio**: identificarea similarităților și diferențelor între fișiere
- **Clasificarea muzicii**: recunoașterea genurilor, instrumentelor și stilurilor
- **Analiza calității**: detectarea zgomotului și artefactelor
- **Recomandări audio**: găsirea de piese similare bazate pe caracteristici

În aplicația ta de comparare audio, aceste caracteristici contribuie la calculul scorului general de similaritate, ajutând la determinarea cât de asemănătoare sunt două fișiere audio.

