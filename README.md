# Linkedin Scraper

Zbiera dane użytkowników LinkedIn

## Spis treści
- [Instalacja](#instalacja)
- [Konfiguracja](#konfiguracja)
- [Użytkowanie](#użytkowanie)
  - [Przykładowe użycie](#przykładowe-użycie)
  - [Zbieranie danych użytkownika](#zbieranie-danych-użytkownika)
  - [Zbieranie danych firmy](#zbieranie-danych-firmy)
  - [Zbieranie danych oferty pracy](#zbieranie-danych-oferty-pracy)
  - [Zbieranie danych wyszukiwania pracy](#zbieranie-danych-wyszukiwania-pracy)
  - [Zbieranie danych ze stron wymagających wcześniejszego logowania](#zbieranie-danych-ze-stron-wymagających-wcześniejszego-logowania)
  - [Zbieranie danych ze stron i automatyczne logowanie](#zbieranie-danych-ze-stron-i-automatyczne-logowanie)
- [API](#api)
  - [Osoba](#osoba)
  - [Firma](#firma)
- [Wkład](#wkład)

## Instalacja

```bash
pip3 install --user linkedin_scraper
```

AntiScam profile-text analysis is optional. Install the integration with:

```bash
pip install "linkedin_scraper[antiscam]"
```

The AntiScam engine requires its trained model. From a checkout of the
`Kondexor2000/antiscam` repository, install its dependencies and run
`python train.py` before enabling analysis.
## Ustawienia

Najpierw musisz ustawić lokalizację chromedriver poprzez

```bash
export CHROMEDRIVER=~/chromedriver
```

## Uzycie
To use it, just create the class.

### Przykladowe Uzycie 
```python
from linkedin_scraper import Person, actions
from selenium import webdriver
driver = webdriver.Chrome()

email = "some-email@email.address"
password = "password123"
actions.login(driver, email, password) # if email and password isnt given, it'll prompt in terminal
person = Person("https://www.linkedin.com/in/joey-sham-aa2a50122", driver=driver)
```

To scan the collected profile text with AntiScam, pass `analyze_scam=True`:

```python
person = Person(
    "https://www.linkedin.com/in/example",
    driver=driver,
    analyze_scam=True,
)
print(person.scam_assessment)
```

You can also call `person.analyze_scam_risk()` after scraping. The result
assesses scam-like language and links in the collected text; it does not verify
the member's identity or establish that a profile is fraudulent.

The AntiScam end-to-end test uses the real scoring engine and a trained model.
From the AntiScam checkout, run `python train.py`, then from this repository
set `PYTHONPATH` to the AntiScam checkout root (the directory containing the
`antiscam` package), then run `python -m pytest test/test_antiscam_e2e.py -q`
with the AntiScam package installed (for example,
`pip install "linkedin_scraper[antiscam]"`). In PowerShell:

```powershell
$env:PYTHONPATH = (Resolve-Path ..\..\antiscam).Path
python -c "import antiscam; print(antiscam.__file__)"
python -m pytest test/test_antiscam_e2e.py -q
```

**NOTE**: The account used to log-in should have it's language set English to make sure everything works as expected.

### Scraping Użytkowników
```python
from linkedin_scraper import Person
person = Person("https://www.linkedin.com/in/andre-iguodala-65b48ab5")
```

### Scraping Firm
```python
from linkedin_scraper import Company
company = Company("https://ca.linkedin.com/company/google")
```

### Scraping Ofert Pracy
```python
from linkedin_scraper import JobSearch, actions
from selenium import webdriver

driver = webdriver.Chrome()
email = "some-email@email.address"
password = "password123"
actions.login(driver, email, password) # if email and password isnt given, it'll prompt in terminal
input("Press Enter")
job = Job("https://www.linkedin.com/jobs/collections/recommended/?currentJobId=3456898261", driver=driver, close_on_complete=False)
```

### Scraping Wyszukiwania Ofert Pracy
```python
from linkedin_scraper import JobSearch, actions
from selenium import webdriver

driver = webdriver.Chrome()
email = "some-email@email.address"
password = "password123"
actions.login(driver, email, password) # if email and password isnt given, it'll prompt in terminal
input("Press Enter")
job_search = JobSearch(driver=driver, close_on_complete=False, scrape=False)
# job_search contains jobs from your logged in front page:
# - job_search.recommended_jobs
# - job_search.still_hiring
# - job_search.more_jobs

job_listings = job_search.search("Machine Learning Engineer") # returns the list of `Job` from the first page
```

### Scraping stron wymagających logowania
1. Run `ipython` or `python`
2. In `ipython`/`python`, run the following code (you can modify it if you need to specify your driver)
3. 
```python
from linkedin_scraper import Person
from selenium import webdriver
driver = webdriver.Chrome()
person = Person("https://www.linkedin.com/in/andre-iguodala-65b48ab5", driver = driver, scrape=False)
```
4. Login to Linkedin
5. [OPTIONAL] Logout of Linkedin
6. In the same `ipython`/`python` code, run
```python
person.scrape()
```

The reason is that LinkedIn has recently blocked people from viewing certain profiles without having previously signed in. So by setting `scrape=False`, it doesn't automatically scrape the profile, but Chrome will open the linkedin page anyways. You can login and logout, and the cookie will stay in the browser and it won't affect your profile views. Then when you run `person.scrape()`, it'll scrape and close the browser. If you want to keep the browser on so you can scrape others, run it as 

**NOTE**: For version >= `2.1.0`, scraping can also occur while logged in. Beware that users will be able to see that you viewed their profile.

```python
person.scrape(close_on_complete=False)
``` 
so it doesn't close.

### Scraping stron z automatycznym logowaniem
From verison **2.4.0** on, `actions` is a part of the library that allows signing into Linkedin first. The email and password can be provided as a variable into the function. If not provided, both will be prompted in terminal.

```python
from linkedin_scraper import Person, actions
from selenium import webdriver
driver = webdriver.Chrome()
email = "some-email@email.address"
password = "password123"
actions.login(driver, email, password) # if email and password isnt given, it'll prompt in terminal
person = Person("https://www.linkedin.com/in/andre-iguodala-65b48ab5", driver=driver)
```


## API

### Osoba
A Person object can be created with the following inputs:

```python
Person(linkedin_url=None, name=None, about=[], experiences=[], educations=[], interests=[], accomplishments=[], company=None, job_title=None, driver=None, scrape=True)
```
#### `linkedin_url`
This is the linkedin url of their profile

#### `name`
This is the name of the person

#### `about`
This is the small paragraph about the person

#### `experiences`
This is the past experiences they have. A list of `linkedin_scraper.scraper.Experience`

#### `educations`
This is the past educations they have. A list of `linkedin_scraper.scraper.Education`

#### `interests`
This is the interests they have. A list of `linkedin_scraper.scraper.Interest`

#### `accomplishment`
This is the accomplishments they have. A list of `linkedin_scraper.scraper.Accomplishment`

#### `company`
This the most recent company or institution they have worked at. 

#### `job_title`
This the most recent job title they have. 

#### `driver`
This is the driver from which to scraper the Linkedin profile. A driver using Chrome is created by default. However, if a driver is passed in, that will be used instead.

For example
```python
driver = webdriver.Chrome()
person = Person("https://www.linkedin.com/in/andre-iguodala-65b48ab5", driver = driver)
```

#### `scrape`
When this is **True**, the scraping happens automatically. To scrape afterwards, that can be run by the `scrape()` function from the `Person` object.


#### `scrape(close_on_complete=True)`
This is the meat of the code, where execution of this function scrapes the profile. If *close_on_complete* is True (which it is by default), then the browser will close upon completion. If scraping of other profiles are desired, then you might want to set that to false so you can keep using the same driver.

 


### Firma

```python
Company(linkedin_url=None, name=None, about_us=None, website=None, headquarters=None, founded=None, company_type=None, company_size=None, specialties=None, showcase_pages=[], affiliated_companies=[], driver=None, scrape=True, get_employees=True)
```

#### `linkedin_url`

#### `name`
This is the name of the company

#### `about_us`
The description of the company

#### `website`
The website of the company

#### `headquarters`
The headquarters location of the company

#### `founded`
When the company was founded

#### `company_type`
The type of the company

#### `company_size`
How many people are employeed at the company

#### `specialties`
What the company specializes in

#### `showcase_pages`
Pages that the company owns to showcase their products

#### `affiliated_companies`
Other companies that are affiliated with this one

#### `driver`
This is the driver from which to scraper the Linkedin profile. A driver using Chrome is created by default. However, if a driver is passed in, that will be used instead.

#### `get_employees`
Whether to get all the employees of company

For example
```python
driver = webdriver.Chrome()
company = Company("https://ca.linkedin.com/company/google", driver=driver)
```


#### `scrape(close_on_complete=True)`
This is the meat of the code, where execution of this function scrapes the company. If *close_on_complete* is True (which it is by default), then the browser will close upon completion. If scraping of other companies are desired, then you might want to set that to false so you can keep using the same driver.


