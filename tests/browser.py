"""Optional V3 browser QA; requires Python Playwright and a permitted Chromium browser."""
from playwright.sync_api import sync_playwright
from pathlib import Path
import os
BASE=os.getenv('CARTECH_URL','http://127.0.0.1:4173/')
OUT=Path('docs/screenshots'); OUT.mkdir(parents=True,exist_ok=True)
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH') or None,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1440,'height':1000},accept_downloads=True)
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto(BASE);page.locator('main h1').wait_for()
    for w in [375,768,1024,1440]:
        page.set_viewport_size({'width':w,'height':900})
        for route in ['home','services','parts','locations','booking','dashboard','privacy','gallery','quotation','packages','facts']:
            page.goto(BASE+'#'+route);page.wait_for_timeout(150)
            assert page.locator('main h1').count()==1,(w,route)
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth+1'),(w,route)
        page.goto(BASE+'#home');page.screenshot(path=str(OUT/f'home-{w}.png'))
    page.goto(BASE+'#home');page.locator('[data-quote-service="brakes"]').first.click();assert page.locator('#quote-request [name=requested] option:checked').count()>=1;page.goto(BASE+'#dashboard');page.locator('[data-admin="overview"]').click();page.locator('#desk-branch').select_option('tinago');page.locator('[data-admin="help"]').click();page.locator('[data-training="0"]').check();page.reload();page.locator('[data-admin="help"]').click();assert page.locator('[data-training="0"]').is_checked();page.goto(BASE+'#home');page.set_viewport_size({'width':375,'height':900});page.locator('.menu-toggle').click();page.locator('nav a[href="#services"]').click();assert page.locator('main h1').inner_text()=='Automotive services'
    page.set_viewport_size({'width':1440,'height':1000});page.locator('#service-search').fill('brake pads');assert page.locator('.service-card').count()==1;page.locator('[data-detail="brakes"]').click();page.keyboard.press('Escape');assert not page.locator('dialog').is_visible()
    page.goto(BASE+'#locations');page.locator('[data-branch="tinago"]').click();assert page.locator('[name="branchId"]').input_value()=='tinago'
    date=page.evaluate("(()=>{let d=new Date(document.querySelector('[name=date]').min+'T12:00:00Z');d.setUTCDate(d.getUTCDate()+3);while(d.getUTCDay()===0)d.setUTCDate(d.getUTCDate()+1);return d.toISOString().slice(0,10)})()")
    page.locator('[name="date"]').fill(date);page.locator('#booking-form button[type=submit]').click();assert 'available demo time' in page.locator('#form-error').inner_text()
    page.locator('.slot:not([disabled])').first.click();page.locator('#booking-form button[type=submit]').click();assert page.locator('.success').is_visible()
    page.goto(BASE+'#dashboard');page.locator('[data-admin="services"]').click();page.locator('[data-add="services"]').click();page.locator('#catalog-form [name=name]').fill('Demo tire check');page.locator('#catalog-form [name=desc]').fill('Sample service');page.locator('#catalog-form button.btn.primary').click();assert 'Demo tire check' in page.locator('tbody').inner_text()
    page.goto(BASE+'#services');page.locator('#service-search').fill('Demo tire check');assert page.locator('.service-card').count()==1
    page.goto(BASE+'#quotation');page.locator('#quote-request [name=concern]').fill('Fictional brake noise');page.locator('#quote-request button.btn.primary').click();page.locator('#quote-revise').wait_for();page.locator('[data-quote-status="Under assessment"]').click();page.locator('[name=assessment]').fill('Sample inspection');page.locator('[name=lineName]').fill('Sample labor');page.locator('[name=linePrice]').fill('1000');page.locator('#quote-revise button.btn.primary').click();page.locator('[data-quote-status="Accepted"]').click();page.locator('[data-convert]').click();assert page.locator('[name=concern]').input_value()=='Fictional brake noise';page.locator('[name=date]').fill(date);page.locator('.slot:not([disabled])').last.click();page.locator('#booking-form button[type=submit]').click();assert page.locator('.success').is_visible()
    page.goto(BASE+'#dashboard');page.locator('[data-admin="appointments"]').click();assert page.locator('tbody tr').count()>=4
    with page.expect_download() as dl:page.locator('#export').click()
    assert dl.value.suggested_filename=='cartech-demo-appointments.csv'
    page.locator('[data-admin="calendar"]').click();assert page.locator('#cal-branch').is_visible();page.locator('[data-admin="automation"]').click();page.locator('#simulate').click();assert 'Not connected' in page.locator('main').inner_text();page.screenshot(path=str(OUT/'automation.png'))
    assert not errors,errors
    browser.close();print('PASS: 11 routes × 4 widths, sample booking, catalog update, quotation conversion, CSV and automation UI.')
