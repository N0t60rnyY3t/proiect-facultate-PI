# Proiect-Facultate-PI
Proiect Prelucrarea Imaginilor - Multi-Organ Segmentation

State-of-the-Art : https://docs.google.com/document/d/1cKg4D9DxrEL5zmXVV7kAWRA3ovnvokz6t8a6zUpJmZw/edit?tab=t.0

Videoclip: https://drive.google.com/file/d/1nz7B6ISUf8MfrqP8XZay8dntBtDv7QuE/view?usp=drive_link

Prezentare: https://docs.google.com/presentation/d/1UKirvkzieJKmAJ6PfIbslOjzzQ0qppDr/edit?usp=drive_link&ouid=104273754484032316732&rtpof=true&sd=true

# I. Analiza Literaturii de Specialitate

| Nr. | Autor(i)/An | Titlul articolului/proiectului | Aplicație/Domeniu | Tehnologii utilizate | Metodologie/Abordare | Rezultate | Limitari | Comentarii suplimentare |
|---|---|---|---|---|---|---|---|---|
| 1 | S. M. Rolfe, S. M. Whikehart, A. M. Maga / 2023 | “Deep learning enabled multi-organ segmentation of mouse embryos”. MEMOS (Mouse Embryo Multi-Organ Segmentation) | imagistică biomedicală, genetică funcțională și fenotipare la șoarecei. Aplicatie: segmentarea automată a 50 de structuri anatomice la embrioni de șoarece, pentru a măsura volumul și forma organelor și a detecta anomalii în liniile knockout. | Deep Learning, UNETR, PyTorch, MONAI, 3D Slicer | se foloseste o retea neuronala de tip UNETR, antrenata pe imagini micro-CT 3D ale embrionilor de soarece. Segmentarile au fost generate prin metode de inregistrare bazate pe atlas. datele au fost impartite în seturi de antrenare, validare și testare, unde a fost antrenat cu PyTorch și MONAI Modelul a fost integrat în 3D Slicer pentru vizualizare, corectare și analiză semi-automată a 50 de structuri anatomice | Obtine scor Dice mediu de 0,91 pe setul de test segmentarea a 50 de structuri în aprox 22 de sec cu GPU detectarea unor anomalii anatomice la soareci modificati genetic | performanta redusa pentru srtucturi foarte mici ( de ex vertebre 0.64 sau venntriculul drept de 0.63) posibile erori de subsegmentare rezolutie limitata de memoria GPU și posibila influența a anatomiei normale asupra segmentarii mutantilor | instrument open-source integrat în 3D Slicer destinat cercetatorilor fără experienta în programare permite vizualizarea, editarea și analiza segmentailor. Modelul poate fi reantrenat pentry alte seturi de date sau structuri anatomice |
| 2 | Fabian Isensee, Tassilo Wald, Constantin Ulrich, Michael Baumgartner, Saikat Roy, Klaus Maier-Hein & Paul F. Jäger / 2024 | “nnU-Net Revisited: A Call for Rigorous Validation in 3D Medical Image Segmentation” | Segmentarea automată a imaginilor medicale tridimensionale, utilizată pentru identificarea și delimitarea organelor, țesuturilor. Metoda poate fi aplicată pentru imagini CT, dar și imagini MRI | Utilizează Python, PyTorch și frameworkul open-source nnU-Net. Are nevoie de imagini medicale și calculator (recomandat cu GPU) pentru antrenarea modelului. | nnU-Net automatizează pregătirea unui model de segmentare: 1) analizează imaginile disponibile 2) stabilește modul de preprocesare, 3) configurează rețeaua neuronală și adaptează antrenarea la caracteristicile setului de date. Modelul învață din imagini verificate de specialiști și apoi poate delimita automat aceleași tipuri de structuri în imagini noi. | Performanța este evaluată prin scorul Dice, care măsoară cât de bine se suprapun segmentele generate de model cu delimitările de referință. În experimentele nnU-Net standard a obținut aproximativ 83% pe BTCV și 89% pe AMOS. | Deși automatizează configurarea modelului, nnU-Net necesită date de antrenare etichetate și resurse de calcul adecvate. Calitatea rezultatelor depinde de diversitatea imaginilor și de corectitudinea adnotărilor. Un model antrenat pentru anumite organe nu va segmenta automat orice structură nouă fără adaptare și antrenare suplimentară. | nnU-Net oferă un punct de plecare solid, fără a necesita proiectarea de la zero a întregii rețele și a procesului de antrenare. |
| 3 | Saikat Roy, Gregor Koehler, Constantin Ulrich, Michael Baumgartner, Jens Petersen, Fabian Isensee, Paul F. Jäger & Klaus H. Maier-Hein / 2023 | “MedNeXt: Transformer-driven Scaling of ConvNets for Medical Image Segmentation” | Segmentarea automată a imaginilor medicale 3D, în special identificarea și delimitarea organelor și tumorilor. Folosit pentru segmentarea tumorilor renale din CT și a tumorilor cerebrale din MRI. | Modelul este implementat în Python folosind PyTorch. Autorii utilizează și pipeline-ul de antrenare nnU-Net. | MedNeXt folosește o rețea neuronală convoluțională 3D de tip encoder–decoder. Aceasta învață să identifice caracteristici ale organelor din imagini și să genereze măști care delimitează fiecare structură. | Se folosește scorul Dice, care măsoară cât de bine se suprapun regiunile segmentate automat cu cele de referință. În experimentele varianta MedNeXt-L a obținut aproximativ 85% pe BTCV și 90% pe AMOS22 | Antrenarea pe imagini 3D necesită resurse de calcul foarte mari și consum mare de memorie. Performanța depinde de datele utilizate și nu este garantat că aceleași rezultate se vor obține pe alte aparate sau pe alte categorii de pacienți. | Este o alternativa la nnU-Net, pot fi comparate cele doua modele pe acelasi set de imagini CT pentru o analiza completa. |
| 4 | Tugba Akinci D’Antonoli, Lucas K. Berger, Ashraya K. Indrakanti, Nathan Vishwanathan, Jakob Weiss / 2025 | “TotalSegmentator MRI: Robust Sequence-independent Segmentation of Multiple Anatomic Structures in MRI” | TotalSegmentator este un instrument bazat pe AI destinat segmentării automate a structurilor din imagini medicale CT și MRI. Poate identifica organe, dar și oase, mușchi și vase de sânge. Este util pentru analiza imaginilor medicale, măsurarea volumului organelor și cercetarea medicală. | Instrumentul este dezvoltat în Python și utilizează PyTorch și arhitectura nnU-Net. | Modelul a fost antrenat pe imagini medicale în care structurile anatomice au fost deja delimitate. Pentru o imagine nouă, modelul generează automat măști care arată ce regiuni aparțin fiecărui organ sau fiecărei structuri. | Performanța a fost evaluată cu ajutorul scorului Dice, care măsoară cât de bine se suprapun regiunile identificate de model cu delimitările realizate ca referință . În studiul CT, modelul a obținut 94%, respectiv 84% în testarea MRI | Modelul poate face erori la structuri mici și poate avea rezultate mai slabe atunci când imaginile diferă de cele întâlnite în timpul antrenării. | TotalSegmentator poate fi folositor în verificare deoarece poate obține rezultate fără antrenarea unui model de la zero. |
| 5 | Tang et al / 2022 | “Self-Supervised Pre-Training of Swin Transformers for 3D Medical Image Analysis” | imagistica medicala 3D și segmentare multi-organ automata pe imagini CT metoda este utilizata pentru identificarea și delimitarea simultana a mai multor organe și structuri anatomice, în special în regiunea abdominala, facilitand analiza volumetrica și studiul morfologiei organelor | Swin Transformer, Swin UNETR, Deep Learning, PyTorch, MONAI | preantrenarea auto-supervizata a encoderului Swin Transformer pe 5050 de volume CT folosind 3 sarcini: reconstruirea regiunilor mascate, predictia rotatiei 3D și invatarea contrastiva | Scor Dice de 0,908 pentru segmentarea a 13 organe în setul BTCV; scor Dice mediu de 78,68% pe cele 10 sarcini MSD. | Preantrenarea reduce necesarul de date adnotate și îmbunătățește performanța segmentării. Modelul a fost preantrenat pe imagini CT, iar transferul catre RMN este limitat de diferențele dintre modalitățile imagistice. Antrenarea necesită resurse de calcul ridicate | cod disponibil prin MONAI. Arhitectura poate fi utilizata pentru segmentarea mai multor organe și regiuni anatomice fiind relevanta pentru dezvoltarea sistemelor automate de analiza imaginilor medicale 3D |

# II. Schema Bloc a Aplicatiei

Imagine cu schea bloc
( https://drive.google.com/file/d/1zSybaPR17A575LkhjkkNlNt7odtRvkdN/view?usp=drive_link )

### 1. Modulul de Formatare si Standardizare - User Input 
**Rol**: Asigura compatibilitatea datelor de intrare cu cerințele stricte ale framework-ului.     
**Descriere**: 
    - Imaginile brute (de obicei format DICOM) sunt convertite în formatul NIfTI comprimat (.nii.gz).  
    - Datele sunt organizate in structura de foldere specifica (antrenare/testare)   
    - Trebuie facuta maparea etichetelor pentru fiecare organ (ficat, splina, etc.) și a tipului de imagine (CT/RMN), manual intr-un fisier dataset.json.   

### 2. Modulul de Analiza si Planificare (Data Fingerprinting)
**Rol**: Automatizeaza deciziile de prelucrare a datelor.    
**Descriere**: 
    - Sistemul extrage "amprenta" setului de date citind antetele imaginilor.   
    - Analizeaza dimensiunea voxelilor, spatierea si distributia intensitatilor (_valorilor Hounsfield_).    
    - Pe baza resurselor disponibile si datelor, genereaza automat parametrii optimi pentru arhitectura retelei, dimensiunea patch-urilor 3D și dimensiunea batch-ului.    

### 3. Modulul de Preprocesare Dinamica
**Rol**: Uniformizează datele fizice pentru a facilita învățarea.    
**Descriere**: Aplica trei transformari matematice esențiale:    
    a. _Cropping_: elimina zgomotul de fundal (aerul) din jurul pacientului, ceea ce optimizeaza memoria utilizata.    
    b. _Resampling_: transforma volumele cu rezolutii inegale intr-o grila spatiala cu voxeli cuburi perfecte.   
    c. _Normalizare_: taie valorile extreme și aplică normalizarea z-score (globală pentru CT, individuală pentru RMN).    

### 4. Modulul de Antrenare a Modelului
**Rol**: Învățarea caracteristicilor anatomice.
**Descriere**: 
    - Utilizeaza o arhitectura convolutionala 3D (3d_fullres U-Net sau ResEnc U-Net).    
    - Reteaua primeste patch-uri 3D decupate din imagini, aplicandu-se in timp real tehnici de augmentare a datelor (rotatii, zgomot, ajustari de contrast) pentru asigura invatarea modelului pe pacienți noi.   

### 5. Modulul de Inferență (Predicție pe date noi)  
**Rol**: Generarea predicțiilor pe scanări nevăzute anterior.   
**Descriere**:    
    - O scanare noua este procesata folosind tehnica "Sliding Window" (fereastră glisantă).    
    - Reteaua scaneaza volumul 3D pe bucati (patch-uri) care se suprapun la margini.   
    - Se aplică o ponderare Gaussiana pentru a imbina uniform patch-urile si a evita artefactele vizibile la granitele dintre ele.   

### 6. Modulul de Post-procesare și Reconstrucție
**Rol**: Rafinarea măștilor finale și exportul lor.   
**Descriere**:    
    - Sistemul aplica algoritmi de filtrare bazata pe componente conectate (elimină fragmente mici izolate de tesut prezise gresit în afara ficatului).    
    - La final, volumul segmentat este convertit invers, din spațiul izotropic de lucru inapoi in rezolutia si geometria fizica originala a pacientului.    


# III. Overview
**Scopul proiectului**: Usurarea segmentarii organelor abdominale precum CT 3D. Deoarece segmentarea manuala este un proces de durata, vulnerabil la variabilitate subiectiva intre medici si dificil de scalat in fluxul clinic zilnic, modelul propus urmareste automatizarea acestui procces prin utilizarea arhitecturii nnU-Net (No-New-Net).
**Obiectiv**: Dezvoltarea unei rețele neuronale robuste, capabile să identifice și să segmenteze automat principalele organe abdominale, precum ficatul, rinichii și splina. Sistemul urmărește să funcționeze pe mai multe tipuri de imagistică medicală, atât CT, cât și RMN, atingând o performanță de cel puțin 80% scor Dice.


# IV. Dataset
**Sursa de date principal (baseline)**: **CHAOS**, utilizat pentru segmentarea binara a ficatului din volumele CT abdominale (regasit in folderul: "Dataset002_CHAOS").       
**Setuk de date extins(multi-organ)**: **FLARE22**, utilizat pentru scalarea sistemului la segmentarea simultana a 13 organe abdominale din scanari CT (FLAREs_*). Baza de date provine din MICCAI FLARE 2022 si este pusa la dispozitie pentru cercetare stiintifica, incluzand adnotari de medici radiologi.       


### Caracteristicile volumelor
**Dataset002_CHAOS (Baseline):**      
    **Numar total de scanari:** 20 volume CT abdominale adnotate, stocate în format NIfTI comprimat (.nii.gz).      
    **Dimensiuni tipice și rezoluție spațială:** Dimensiunea mediană a unui volum este de 110 × 512 × 512 voxeli (110 felii axiale cu rezoluție în plan de 512 × 512), având o spațiere spațială mediană de 1.60 mm × 0.69 mm × 0.69 mm      
    **Împărțirea datelor:** Validare încrucișată pe 5 fold-uri, unde în fold_0 sunt utilizate 16 volume pentru antrenare (80%) și 4 volume pentru validare (20%), alături de un director dedicat cazurilor noi de inferență/testare.      

**FLARE22 (Extins Multi-Organ):**      
    **Număr total de scanări:** 50 volume CT abdominale adnotate în setul de dezvoltare (.nii.gz), plus scanări dedicate evaluării/testării (FLARETs).      
    **Dimensiuni tipice și rezoluție spațială:** Volume CT 3D cu rezoluție în plan de 512 × 512 și număr variabil de felii axiale (~100–200), cu spațiere anizotropă resamplată automat de pipeline-ul nnU-Net la spațierea mediană a setului.      
    **Împărțirea datelor:**Validare încrucișată pe 5 fold-uri (40 volume pentru antrenare și 10 volume pentru validare per fold, raport 80% / 20%) și set separat de testare.      


### Clasele de segmentare
**Dataset002_CHAOS (segmentare binară ficat):**      
    0 = background (Fundal / țesuturi neetichetate)       
    1 = liver (Ficat)       
**Pentru FLARE22 (segmentare multi-organ, 13 structuri anatomice):**      
    0 = background (Fundal / țesuturi neetichetate)      
    1 = liver (Ficat)      
    2 = right_kidney (Rinichi drept)      
    3 = spleen (Splină)      
    4 = pancreas (Pancreas)      
    5 = aorta (Aortă)      
    6 = inferior_vena_cava (Venă cavă inferioară)      
    7 = right_adrenal_gland (Glandă suprarenală dreaptă)      
    8 = left_adrenal_gland (Glandă suprarenală stângă)      
    9 = gallbladder (Vezică biliară)      
    10 = esophagus (Esofag)      
    11 = stomach (Stomac)      
    12 = duodenum (Duoden)      
    13 = left_kidney (Rinichi stâng)      

    
# X. Requirements și intalare
### 1. Clonarea repozitoriului și creare mediu virtual
```
git clone [https://github.com/ManolicaMatei/Proiect_Segmentare_Organe.git](https://github.com/ManolicaMatei/Proiect_Segmentare_Organe.git)
cd Proiect_Segmentare_Organe

python -m venv venv

# Windows:
venv\Scripts\activate
# Linux/macOS:
source venv/bin/activate
```

### 2. Instalare PyTorch cu suport GPU (CUDA)
``` pip install torch torchvision torchaudio --index-url [https://download.pytorch.org/whl/cu121](https://download.pytorch.org/whl/cu121) ```

### 3. Instalarea dependențelor proiectului     
``` pip install -r requirements.txt ```

### 4. Crearea structurii de fișiere necesare proiectului
```
# Windows
@echo off
mkdir nnunet_data\nnUNet_raw 2>nul
mkdir nnunet_data\nnUNet_preprocessed 2>nul
mkdir nnunet_data\nnUNet_results 2>nul
mkdir custom_trainers 2>nul
mkdir inference 2>nul
mkdir inference\chaos_input 2>nul
mkdir inference\chaos_output 2>nul
mkdir inference\flare_input 2>nul
mkdir inference\flare_output 2>nul
```

```
# Linux/macOS
mkdir -p nnunet_data/nnUNet_raw \
         nnunet_data/nnUNet_preprocessed \
         nnunet_data/nnUNet_results \
         custom_trainers \
         inference/chaos_input \
         inference/chaos_output \
         inference/flare_input \
         inference/flare_output
```



### 5. Setarea variabilelor de mediu pentru nnU-Net & trainer personalizat
```
# Windows
$env:nnUNet_raw="path\nnunet_data\nnUNet_raw"
$env:nnUNet_preprocessed="path\nnunet_data\nnUNet_preprocessed"
$env:nnUNet_results="path\nnunet_data\nnUNet_results"
$env:nnUNet_extTrainer="path\Proiect_Segmentare_Organe\custom_trainers"

# Linux/macOS
export nnUNet_raw="path/nnunet_data/nnUNet_raw"
export nnUNet_preprocessed="path/nnunet_data/nnUNet_preprocessed"
export nnUNet_results="path/nnunet_data/nnUNet_results"
export nnUNet_extTrainer="path/Proiect_Segmentare_Organe/custom_trainers"
```

### 6. Descarcarea 3D Slicer și vizualizare rezultate
1. Descarcati programul **3D Slicer** de pe https://slicer.org
2. Drag & Drop volum CT 3D de intrare (ex: FLARE_pacient1_0000.nii.gz) în aplicație
3. Drag & Drop masca generată prin inferență (ex: FLARE_pacient1.nii.gz) peste imagine folosind opțiunea **Segmentation** pentru a suprapune masca peste organe

