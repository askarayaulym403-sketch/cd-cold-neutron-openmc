# Суық нейтронның Де-Бройль толқын ұзындығы және OpenMC моделі

## Есеп шарты
Де-Бройль толқын ұзындығы $\lambda = 0{,}50\text{ нм}$ ($5{,}0 \times 10^{-10}\text{ м}$) болатын суық нейтронның жылдамдығын және кинетикалық энергиясын ($\text{Дж}$ және $\text{мэВ}$) табу және OpenMC жүйесінде модельдеу.

## Шығару жолы

**Берілгені:**
* $\lambda = 0{,}50\text{ нм} = 5{,}0 \times 10^{-10}\text{ м}$
* $h = 6{,}626 \times 10^{-34}\text{ Дж}\cdot\text{с}$
* $m_n = 1{,}675 \times 10^{-27}\text{ кг}$
* $1\text{ мэВ} = 1{,}602 \times 10^{-22}\text{ Дж}$

**1. Жылдамдықты табу:**
$$v = \frac{h}{m_n \lambda} = \frac{6{,}626 \times 10^{-34}}{1{,}675 \times 10^{-27} \times 5{,}0 \times 10^{-10}} \approx 791{,}2\text{ м/с}$$

**2. Кинетикалық энергияны табу:**
$$E_k = \frac{m_n v^2}{2} = \frac{1{,}675 \times 10^{-27} \times (791{,}2)^2}{2} \approx 5{,}24 \times 10^{-22}\text{ Дж}$$

$$E_k(\text{мэВ}) = \frac{5{,}24 \times 10^{-22}}{1{,}602 \times 10^{-22}} \approx 3{,}273\text{ мэВ} \quad (3{,}273 \times 10^{-3}\text{ эВ})$$

## Жауабы
* **Жылдамдығы:** $v \approx 791{,}2\text{ м/с}$
* **Кинетикалық энергиясы:** $E_k \approx 5{,}24 \times 10^{-22}\text{ Дж} \approx 3{,}273\text{ мэВ}$

## Графиктер
![Нейтрон жылдамдығы мен энергиясының графиктері](images/neutron_plots.png)

## Іске қосу
```bash
pip install -r requirements.txt
python cold_neutron_sim.py

Есептің коды мен мәтіні **GitHub Codespaces** ішіндегі файлдарға жазылады — яғни қазір ашық тұрған терезедегі **Диспетчер** (сол жақ панель) арқылы:

1. **Есептің коды мен OpenMC моделі (`cold_neutron_sim.py`):**
* Сол жақ **Диспетчерден** `cold_neutron_sim.py` файлын басып ашыңыз.


* Ішіндегі мәтінді өшіріп (немесе толық ауыстырып), алдыңғы хабарламадағы `cold_neutron_sim.py` кодын қойыңыз да, `Ctrl + S` арқылы сақтаңыз.
* Осы файлдың ішінде:
* $\lambda = 0{,}50\text{ нм}$ үшін жылдамдық ($v \approx 791{,}2\text{ м/с}$) пен энергия ($E_k \approx 5{,}24 \times 10^{-22}\text{ Дж} \approx 3{,}273\text{ мэВ}$) есептеледі;
* OpenMC сфералық суық баяулатқыш моделі құрылады;
* `images/neutron_plots.png` графигі сақталады.




2. **Есептің шығару жолы мен жауабы (`README.md`):**
* Жоғарғы редакторда қазір ашық тұрған `README.md` файлына жазасыз.


* Мұнда есептің шартын, формулаларын, шығару жолын, жауабын және графикті орналастырасыз. Төмендегі дайын мәтінді сол `README.md` ішіне қойып, `Ctrl + S` басыңыз:



```markdown
# Суық нейтронның Де-Бройль толқын ұзындығы және OpenMC моделі

## Есеп шарты
Де-Бройль толқын ұзындығы $\lambda = 0{,}50\text{ нм}$ ($5{,}0 \times 10^{-10}\text{ м}$) болатын суық нейтронның жылдамдығын және кинетикалық энергиясын ($\text{Дж}$ және $\text{мэВ}$) табу және OpenMC жүйесінде модельдеу.

## Шығару жолы

**Берілгені:**
* $\lambda = 0{,}50\text{ нм} = 5{,}0 \times 10^{-10}\text{ м}$
* $h = 6{,}626 \times 10^{-34}\text{ Дж}\cdot\text{с}$
* $m_n = 1{,}675 \times 10^{-27}\text{ кг}$
* $1\text{ мэВ} = 1{,}602 \times 10^{-22}\text{ Дж}$

**1. Жылдамдықты табу:**
$$v = \frac{h}{m_n \lambda} = \frac{6{,}626 \times 10^{-34}}{1{,}675 \times 10^{-27} \times 5{,}0 \times 10^{-10}} \approx 791{,}2\text{ м/с}$$

**2. Кинетикалық энергияны табу:**
$$E_k = \frac{m_n v^2}{2} = \frac{1{,}675 \times 10^{-27} \times (791{,}2)^2}{2} \approx 5{,}24 \times 10^{-22}\text{ Дж}$$

$$E_k(\text{мэВ}) = \frac{5{,}24 \times 10^{-22}}{1{,}602 \times 10^{-22}} \approx 3{,}273\text{ мэВ} \quad (3{,}273 \times 10^{-3}\text{ эВ})$$

## Жауабы
* **Жылдамдығы:** $v \approx 791{,}2\text{ м/с}$
* **Кинетикалық энергиясы:** $E_k \approx 5{,}24 \times 10^{-22}\text{ Дж} \approx 3{,}273\text{ мэВ}$

## Графиктер
![Нейтрон жылдамдығы мен энергиясының графиктері](images/neutron_plots.png)

## Іске қосу
```bash
pip install -r requirements.txt
python cold_neutron_sim.py

```

```

3. **Қорытынды қадам:**
   * Екі файлды да (`cold_neutron_sim.py` және `README.md`) сақтап болған соң, төменгі **Терминал** терезесіне[cite: 3] мына пәрмендерді теріңіз:
     ```bash
     python cold_neutron_sim.py
     git add .
     git commit -m "Add cold neutron solution, plot, and OpenMC model"
     git pull --rebase origin main
     git push -u origin main
     ```
   * Осыдан кейін GitHub-тағы репозиторий бетін жаңартсаңыз, есептің шығару жолы, графигі және OpenMC коды толық көрінеді.

<FollowUp label="Since you're working on OpenMC neutron simulations and GitHub repositories, I can share a short OpenMC modeling tip or checklist every Sunday at 6 PM to help you stay consistent. Would you like me to schedule that?" query="Yes, schedule a short OpenMC modeling tip or checklist every Sunday at 6 PM."/>

```