import os
import json
import requests
from bs4 import BeautifulSoup
from pexecute.thread import ThreadLoom


def divide_list(lst, n):

    sublist_length = len(lst) // n

    num_larger_sublists = len(lst) % n

    start = 0
    end = sublist_length

    sublists = []

    for i in range(n):
        if i < num_larger_sublists:
            end += 1

        sublists.append(lst[start:end])
        start = end
        end += sublist_length

    return sublists


def main_page_request():

    sess = requests.session()
    url = "https://eudragmdp.ema.europa.eu/inspections/gmpc/searchGMPCompliance.do"
    response = sess.get(url)

    print(response)

    cookies_str = response.headers['Set-Cookie']

    return sess, cookies_str


def search_button_request(sess, cookies_str):


    headers = {
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'Accept-Language': 'en-US,en;q=0.9',
        'Connection': 'keep-alive',
        'Referer': 'https://eudragmdp.ema.europa.eu/inspections/gmpc/searchGMPCompliance.do',
        'Sec-Fetch-Dest': 'iframe',
        'Sec-Fetch-Mode': 'navigate',
        'Sec-Fetch-Site': 'same-origin',
        'Upgrade-Insecure-Requests': '1',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36',
        'sec-ch-ua': '"Google Chrome";v="135", "Not-A.Brand";v="8", "Chromium";v="135"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'Cookie': cookies_str,
        # 'Cookie': 'ema-adc-cookie=2837975212.29214.0000; JSESSIONID=FhFDc4jQFXjafseiivAztf9VgtwvMxhdbNO6MSubJHzV-FjfzNPt!787032445',
    }

    response = sess.get('https://eudragmdp.ema.europa.eu/inspections/keepBeansAlive.do', headers=headers)

    print(response)


def product_page_request(sess, cookies_str):


    headers = {
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'Accept-Language': 'en-US,en;q=0.9',
        'Cache-Control': 'max-age=0',
        'Connection': 'keep-alive',
        'Content-Type': 'application/x-www-form-urlencoded',
        'Origin': 'https://eudragmdp.ema.europa.eu',
        'Referer': 'https://eudragmdp.ema.europa.eu/inspections/gmpc/searchGMPCompliance.do',
        'Sec-Fetch-Dest': 'document',
        'Sec-Fetch-Mode': 'navigate',
        'Sec-Fetch-Site': 'same-origin',
        'Sec-Fetch-User': '?1',
        'Upgrade-Insecure-Requests': '1',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36',
        'sec-ch-ua': '"Google Chrome";v="135", "Not-A.Brand";v="8", "Chromium";v="135"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'Cookie': cookies_str,
    }

    data = {
        'formid': 'frmGMPCSearch',
        'certificateNumber': '',
        'fromDate': '',
        'toDate': '',
        'dunsNumber1': '',
        'dunsNumber2': '',
        'dunsNumber3': '',
        'siteName': '',
        'city': '',
        'country': 'all.countries',
        'postcode': '',
        'omsOrganisationId': '',
        'omsLocationId': '',
        'gmpcRefKey': '',
        'ncaRefKey': '',
        'additionalDetailsOnUnitsInspected': '',
        'miaAuthNumber': '',
        'includeNcr': 'on',
        'btnSearchGMPC': 'clicked',
        'isReset': 'true',
    }

    response = sess.post(
        'https://eudragmdp.ema.europa.eu/inspections/gmpc/searchGMPCompliance.do',
        headers=headers,
        data=data,
    )

    print(response)


def fetch_product_data(reference_number, sess, cookies_str):


    headers = {
        'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
        'Accept-Language': 'en-US,en;q=0.9',
        'Connection': 'keep-alive',
        'Referer': 'https://eudragmdp.ema.europa.eu/inspections/gmpc/searchGMPCompliance.do',
        'Sec-Fetch-Dest': 'document',
        'Sec-Fetch-Mode': 'navigate',
        'Sec-Fetch-Site': 'same-origin',
        'Sec-Fetch-User': '?1',
        'Upgrade-Insecure-Requests': '1',
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36',
        'sec-ch-ua': '"Google Chrome";v="135", "Not-A.Brand";v="8", "Chromium";v="135"',
        'sec-ch-ua-mobile': '?0',
        'sec-ch-ua-platform': '"Windows"',
        'Cookie': cookies_str,
    }

    params = {
        'ctrl': 'searchGMPCResultControlList',
        'action': 'Drilldown',
        'param': f'{reference_number}',
    }

    response = sess.get(
        'https://eudragmdp.ema.europa.eu/inspections/gmpc/searchGMPCompliance.do',
        params=params,
        headers=headers,
    )

    print(response, " -------------product_page_response---------------- ", reference_number)

    folder_name = "product_htmls"
    if not os.path.exists(folder_name):
        os.makedirs(folder_name)

    with open(os.path.join(f"product_htmls/{reference_number}.html"), 'w', encoding='utf-8') as f:
        f.write(response.text)

    soup = BeautifulSoup(response.text, 'html.parser')

    return soup.text


def pagination(counts, idx):

    all_data = []

    sess, cookies_str = main_page_request()
    search_button_request(sess, cookies_str)
    product_page_request(sess, cookies_str)

    for count in counts:

        with open("scrape_page_numbers.json", 'r', encoding='utf-8') as ss:
            scrape_page = json.loads(ss.read())

        if count in scrape_page:
            continue

        headers = {
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
            'Accept-Language': 'en-US,en;q=0.9',
            'Cache-Control': 'max-age=0',
            'Connection': 'keep-alive',
            'Content-Type': 'application/x-www-form-urlencoded',
            'Origin': 'https://eudragmdp.ema.europa.eu',
            'Referer': 'https://eudragmdp.ema.europa.eu/inspections/gmpc/searchGMPCompliance.do',
            'Sec-Fetch-Dest': 'document',
            'Sec-Fetch-Mode': 'navigate',
            'Sec-Fetch-Site': 'same-origin',
            'Sec-Fetch-User': '?1',
            'Upgrade-Insecure-Requests': '1',
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36',
            'sec-ch-ua': '"Google Chrome";v="135", "Not-A.Brand";v="8", "Chromium";v="135"',
            'sec-ch-ua-mobile': '?0',
            'sec-ch-ua-platform': '"Windows"',
            'Cookie': cookies_str,
        }

        data = {
            'formid': 'frmGMPCSearch',
            'certificateNumber': '',
            'fromDate': '',
            'toDate': '',
            'dunsNumber1': '',
            'dunsNumber2': '',
            'dunsNumber3': '',
            'siteName': '',
            'city': '',
            'country': 'all.countries',
            'postcode': '',
            'omsOrganisationId': '',
            'omsLocationId': '',
            'gmpcRefKey': '',
            'ncaRefKey': '',
            'additionalDetailsOnUnitsInspected': '',
            'miaAuthNumber': '',
            'includeNcr': 'on',
            'btnSearchGMPC': 'clicked',
            'isReset': 'true',
        }


        response = sess.post(
            f'https://eudragmdp.ema.europa.eu/inspections/gmpc/searchGMPCompliance.do?ctrl=searchGMPCResultControlList&action=Page&param={count}',
            headers=headers,
            data=data,
        )
        print(response," ----------pagination_response----------- ", count)

        folder_name = "pagination_html"
        if not os.path.exists(folder_name):
            os.makedirs(folder_name)

        with open(os.path.join(folder_name, f"{count}_page.html"), 'w', encoding='utf-8') as f:
            f.write(response.text)

        soup = BeautifulSoup(response.text, 'html.parser')

        cls_list = ['even', 'odd']
        for cls in cls_list:

            locate_modal_even = soup.find("table",{"class":"lcb"}).find_all("tr",{"class":f"{cls}"})
            for even in locate_modal_even:
                all_certificate = even.find_all("td")
                try:
                    certificate_number = all_certificate[0].text.strip()
                except:
                    certificate_number = ""

                try:
                    certificate_url = all_certificate[0].find("a")['href']
                except:
                    certificate_url = ""

                try:
                    reference_number = all_certificate[1].text.strip()
                except:
                    reference_number = ""

                try:
                    document_type = all_certificate[2].text.strip()
                except:
                    document_type = ""

                try:
                    mia_number = all_certificate[3].text.strip()
                except:
                    mia_number = ""

                try:
                    organisation_identifier = all_certificate[4].text.strip()
                except:
                    organisation_identifier = ""

                try:
                    location_identifier = all_certificate[5].text.strip()
                except:
                    location_identifier = ""

                try:
                    site_name = all_certificate[6].text.strip()
                except:
                    site_name = ""

                try:
                    site_address = all_certificate[7].text.strip()
                except:
                    site_address = ""

                try:
                    city = all_certificate[8].text.strip()
                except:
                    city = ""

                try:
                    postcode = all_certificate[9].text.strip()
                except:
                    postcode = ""

                try:
                    country = all_certificate[10].text.strip()
                except:
                    country = ""

                try:
                    inspection_date = all_certificate[11].text.strip()
                except:
                    inspection_date = ""

                product_page_text = fetch_product_data(reference_number, sess, cookies_str)

                data_payload = {
                    "page_number":count,
                    "certificate_number":certificate_number,
                    "certificate_url":certificate_url,
                    "reference_number":reference_number,
                    "document_type":document_type,
                    "mia_number":mia_number,
                    "organisation_identifier":organisation_identifier,
                    "location_identifier":location_identifier,
                    "site_name":site_name,
                    "site_address":site_address,
                    "city":city,
                    "postcode":postcode,
                    "country":country,
                    "inspection_date":inspection_date,
                    "product_page_text":product_page_text
                }

                all_data.append(data_payload)

                folder_name = "eudragmdp_data"
                if not os.path.exists(folder_name):
                    os.makedirs(folder_name)

                with open(os.path.join(folder_name, f"eudragmadp_data{idx}.json"), 'w', encoding='utf-8') as j:
                    json.dump(all_data, j, indent=4)
        
        with open("scrape_page_numbers.json", 'r', encoding='utf-8') as a:
            scrape_page_json = json.loads(a.read())

        scrape_page_json.append(count)
        with open("scrape_page_numbers.json", 'w', encoding='utf-8') as s:
            json.dump(scrape_page_json, s, indent=4)


def marge_data():

    all_threads_data = []

    with open("threads_marge_data.json", 'r', encoding='utf-8') as a:
        all_threads_data = json.loads(a.read())


    for i in range(0, 10):
        with open(f"eudragmdp_data/eudragmadp_data{i}.json", 'r', encoding='utf-8') as j:
            threads_data = json.loads(j.read())
        for data in threads_data:
            all_threads_data.append(data)

    with open("threads_marge_data.json", 'w', encoding='utf-8') as jj:
        json.dump(all_threads_data, jj, indent=4)


if __name__ == "__main__":

    marge_data()

    scrape_page_numbers = []

    totel_page_list = []
    for i in range(0,2620):
        totel_page_list.append(i)

    number_of_threads = 10
    sub_lists = divide_list(totel_page_list, number_of_threads)
    loom = ThreadLoom(max_runner_cap=number_of_threads)

    for idx, counts in enumerate(sub_lists):
        loom.add_function(pagination, [counts, idx])

    loom.execute()


