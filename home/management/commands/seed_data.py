from django.core.management.base import BaseCommand
from home.models import *
import pandas as pd
import os
from django.conf import settings

class Command(BaseCommand):
    help = 'Seed the database with dummy data'

    def handle(self, *args, **kwargs):
        rows = [
            {'office': 'Commander', 'office_name': None, },
            {'office': 'Deputy Commander', 'office_name': None, },
            {'office': 'CS', 'office_name': None, },
            {'office': 'OCSAFP', 'office_name': None, },
            {'office': 'OVCSAFP', 'office_name': None, },
            {'office': 'OTDCSAFP', 'office_name': None, },
            {'office': 'OJ1', 'office_name': None, },
            {'office': 'OJ2', 'office_name': None, },
            {'office': 'OJ3', 'office_name': None, },
            {'office': 'OJ4', 'office_name': None, },
            {'office': 'OJ5', 'office_name': None, },
            {'office': 'OJ6', 'office_name': None, },
            {'office': 'OJ7', 'office_name': None, },
            {'office': 'OJ8', 'office_name': None, },
            {'office': 'OJ9', 'office_name': None, },
            {'office': 'OJ10', 'office_name': None, },
            {'office': 'AFPSM', 'office_name': None, },
            {'office': 'OESPA', 'office_name': None, },
            {'office': 'OLA', 'office_name': None, },
            {'office': 'OSJS', 'office_name': None, },
            {'office': 'OSSSM', 'office_name': None, },
            {'office': 'OTIA', 'office_name': None, },
            {'office': 'OTIG', 'office_name': None, },
            {'office': 'PAO, AFP', 'office_name': None, },
            {'office': 'AFPCC', 'office_name': None, },
        ]

        # Create Offices
        for row in rows:
            obj, created = Office.objects.update_or_create(
                office=row['office'], defaults=row
            )

        # Define Ranks Data
        rows = [
            {'rank':'GEN', 'rank_full':'General', 'grade':'10', 'type':'Officer'},
            {'rank':'ADM', 'rank_full':'Admiral', 'grade':'10', 'type':'Officer'},
            {'rank':'LTGEN', 'rank_full':'Lieutenant General', 'grade':'9', 'type':'Officer'},
            {'rank':'VADM', 'rank_full':'Vice Admiral', 'grade':'9', 'type':'Officer'},
            {'rank':'MGEN', 'rank_full':'Major General', 'grade':'8', 'type':'Officer'},
            {'rank':'RADM', 'rank_full':'Rear Admiral', 'grade':'8', 'type':'Officer'},
            {'rank':'BGEN', 'rank_full':'Brigadier General', 'grade':'7', 'type':'Officer'},
            {'rank':'COMMO', 'rank_full':'Commodore', 'grade':'7', 'type':'Officer'},
            {'rank':'COL', 'rank_full':'Colonel', 'grade':'6', 'type':'Officer'},
            {'rank':'CAPT', 'rank_full':'Captain', 'grade':'6', 'type':'Officer'},
            {'rank':'LTC', 'rank_full':'Lieutenant Colonel', 'grade':'5', 'type':'Officer'},
            {'rank':'CDR', 'rank_full':'Commander', 'grade':'5', 'type':'Officer'},
            {'rank':'MAJ', 'rank_full':'Major', 'grade':'4', 'type':'Officer'},
            {'rank':'LCDR', 'rank_full':'Lieutenant Commander', 'grade':'4', 'type':'Officer'},
            {'rank':'CPT', 'rank_full':'Captain', 'grade':'3', 'type':'Officer'},
            {'rank':'LT', 'rank_full':'Lieutenant', 'grade':'3', 'type':'Officer'},
            {'rank':'1LT', 'rank_full':'First Lieutenant', 'grade':'2', 'type':'Officer'},
            {'rank':'LTJG', 'rank_full':'Lieutenant Junior Grade', 'grade':'2', 'type':'Officer'},
            {'rank':'2LT', 'rank_full':'Second Lieutenant', 'grade':'1', 'type':'Officer'},
            {'rank':'ENS', 'rank_full':'Ensign', 'grade':'1', 'type':'Officer'},
            {'rank':'FCMS', 'rank_full':'First Chief Master Sergeant', 'grade':'10', 'type':'EP'},
            {'rank':'CMSg', 'rank_full':'Chief Master Sergeant', 'grade':'9', 'type':'EP'},
            {'rank':'MCPO', 'rank_full':'Master Chief Petty Officer', 'grade':'9', 'type':'EP'},
            {'rank':'SMSg', 'rank_full':'Senior Master Sergeant', 'grade':'8', 'type':'EP'},
            {'rank':'SCPO', 'rank_full':'Senior Chief Petty Officer', 'grade':'8', 'type':'EP'},
            {'rank':'CPO', 'rank_full':'Chief Petty Officer', 'grade':'7', 'type':'EP'},
            {'rank':'MSg', 'rank_full':'Master Sergeant', 'grade':'7', 'type':'EP'},
            {'rank':'TSg', 'rank_full':'Technical Sergeant', 'grade':'6', 'type':'EP'},
            {'rank':'PO1', 'rank_full':'Petty officer, first class', 'grade':'6', 'type':'EP'},
            {'rank':'SSg', 'rank_full':'Staff Sergeant', 'grade':'5', 'type':'EP'},
            {'rank':'PO2', 'rank_full':'Petty officer, second class', 'grade':'5', 'type':'EP'},
            {'rank':'Sgt', 'rank_full':'Sergeant', 'grade':'4', 'type':'EP'},
            {'rank':'PO3', 'rank_full':'Petty officer, third class', 'grade':'4', 'type':'EP'},
            {'rank':'Cpl', 'rank_full':'Corporal', 'grade':'3', 'type':'EP'},
            {'rank':'A1C', 'rank_full':'Airman First Class', 'grade':'3', 'type':'EP'},
            {'rank':'SN1', 'rank_full':'Seaman First Class', 'grade':'3', 'type':'EP'},
            {'rank':'AW1C', 'rank_full':'Airwoman First Class', 'grade':'3', 'type':'EP'},
            {'rank':'FN1', 'rank_full':'Fireman First Class', 'grade':'3', 'type':'EP'},
            {'rank':'Pfc', 'rank_full':'Private First Class', 'grade':'2', 'type':'EP'},
            {'rank':'A2C', 'rank_full':'Airman Second Class', 'grade':'2', 'type':'EP'},
            {'rank':'SN2', 'rank_full':'Seaman Second Class', 'grade':'2', 'type':'EP'},
            {'rank':'AW2C', 'rank_full':'Airwoman Second Class', 'grade':'2', 'type':'EP'},
            {'rank':'FN2', 'rank_full':'Fireman Second Class', 'grade':'2', 'type':'EP'},
            {'rank':'Pvt', 'rank_full':'Private', 'grade':'1', 'type':'EP'},
            {'rank':'AM', 'rank_full':'Airman', 'grade':'1', 'type':'EP'},
            {'rank':'ASN', 'rank_full':'Apprentice Seaman', 'grade':'1', 'type':'EP'},
            {'rank':'AW', 'rank_full':'Airwoman', 'grade':'1', 'type':'EP'},
            {'rank':'AF', 'rank_full':'Apprentice Fireman', 'grade':'1', 'type':'EP'},
            {'rank':'Mr', 'rank_full':'Mister', 'grade':'1', 'type':'CHR'},
            {'rank':'Ms', 'rank_full':'Miss', 'grade':'1', 'type':'CHR'},
        ]
        
        # Create or get Rank objects
        for row in rows:
            obj, created = Rank.objects.update_or_create(
                rank=row['rank'], defaults=row
            )
            
        # Create BOS
        rows = [
            {'bos':'PA', 'ms':'PA'},
            {'bos':'PN', 'ms':'PN'},
            {'bos':'PN(M)', 'ms':'PN'},
            {'bos':'PAF', 'ms':'PAF'},
            {'bos':'JAGS', 'ms':'TAS'},
            {'bos':'MC', 'ms':'TAS'},
            {'bos':'NC', 'ms':'TAS'},
            {'bos':'MAC', 'ms':'TAS'},
            {'bos':'DS', 'ms':'TAS'},
            {'bos':'VC', 'ms':'TAS'},
            {'bos':'CHS', 'ms':'TAS'},
            {'bos':'PROF', 'ms':'TAS'},
            {'bos':'CHR', 'ms':'CHR'},
        ]
        
        for row in rows:
            obj, created = BOS.objects.update_or_create(bos=row['bos'], defaults=row)
            
        # Create Roles
        rows = [
            {'role':'System Administrator', },
            {'role':'Admin', },
            {'role':'User', },
            {'role':'Viewer', },
            {'role':'Personnel', },
        ]
        for row in rows:
            obj, created = Role.objects.update_or_create(role=row['role'], defaults=row)

        # Create Status
        rows = [
            {'status':'Active', },
            {'status':'Inactive', },
        ]
        for row in rows:
            obj, created = Status.objects.update_or_create(status=row['status'], defaults=row)

        # Create Ethnicity
        rows = [
            {'ethnicity':"Abaknon", },
            {'ethnicity':"Agta", },
            {'ethnicity':"Agutaynon", },
            {'ethnicity':"Aklanon", },
            {'ethnicity':"Alangan", },
            {'ethnicity':"Alta", },
            {'ethnicity':"Amerasian", },
            {'ethnicity':"Ati", },
            {'ethnicity':"Atta", },
            {'ethnicity':"Ayta (Aeta)", },
            {'ethnicity':"B'laan", },
            {'ethnicity':"Badjao", },
            {'ethnicity':"Bagobo", },
            {'ethnicity':"Balangao", },
            {'ethnicity':"Balangingi", },
            {'ethnicity':"Bangon", },
            {'ethnicity':"Bantoanon", },
            {'ethnicity':"Banwaon", },
            {'ethnicity':"Batak", },
            {'ethnicity':"Bicolano", },
            {'ethnicity':"Binukid", },
            {'ethnicity':"Boholano", },
            {'ethnicity':"Bolinao", },
            {'ethnicity':"Bontoc", },
            {'ethnicity':"Buhid", },
            {'ethnicity':"Butuanon", },
            {'ethnicity':"Caluyanon", },
            {'ethnicity':"Capiznon", },
            {'ethnicity':"Caviteño", },
            {'ethnicity':"Cebuano", },
            {'ethnicity':"Cotabateño", },
            {'ethnicity':"Cuyonon", },
            {'ethnicity':"Davaeño", },
            {'ethnicity':"Ermiteño", },
            {'ethnicity':"Ga'dang", },
            {'ethnicity':"Gaddang", },
            {'ethnicity':"Hanunoo", },
            {'ethnicity':"Higaonon", },
            {'ethnicity':"Ibaloi", },
            {'ethnicity':"Ibanag", },
            {'ethnicity':"Ifugao", },
            {'ethnicity':"Ikalahan", },
            {'ethnicity':"Illanun", },
            {'ethnicity':"Ilocano", },
            {'ethnicity':"Ilonggo", },
            {'ethnicity':"Ilongot", },
            {'ethnicity':"Inonhan", },
            {'ethnicity':"Iraya", },
            {'ethnicity':"Isinai", },
            {'ethnicity':"Isneg", },
            {'ethnicity':"Itneg", },
            {'ethnicity':"Ivatan", },
            {'ethnicity':"Kagayanen", },
            {'ethnicity':"Kalagan", },
            {'ethnicity':"Kalinga", },
            {'ethnicity':"Kamayo", },
            {'ethnicity':"Kankanaey", },
            {'ethnicity':"Kapampangan", },
            {'ethnicity':"Karao", },
            {'ethnicity':"Kasiguranin", },
            {'ethnicity':"Kinaray-a", },
            {'ethnicity':"Kinamiguin", },
            {'ethnicity':"Kolibugan", },
            {'ethnicity':"Magahat", },
            {'ethnicity':"Maguindanaon", },
            {'ethnicity':"Malaweg", },
            {'ethnicity':"Mamanwa", },
            {'ethnicity':"Mandaya", },
            {'ethnicity':"Mansaka", },
            {'ethnicity':"Manguwangan", },
            {'ethnicity':"Manobo", },
            {'ethnicity':"Matigsalug", },
            {'ethnicity':"Maranao", },
            {'ethnicity':"Masbateño", },
            {'ethnicity':"Molbog", },
            {'ethnicity':"Negrense", },
            {'ethnicity':"Palawano", },
            {'ethnicity':"Pangasinense", },
            {'ethnicity':"Paranan", },
            {'ethnicity':"Porohanon", },
            {'ethnicity':"Ratagnon", },
            {'ethnicity':"Romblomanon", },
            {'ethnicity':"Sama", },
            {'ethnicity':"Sambal", },
            {'ethnicity':"Sangil", },
            {'ethnicity':"Subanun", },
            {'ethnicity':"Sulod", },
            {'ethnicity':"Surigaonon", },
            {'ethnicity':"T'boli", },
            {'ethnicity':"Tadyawan", },
            {'ethnicity':"Tagabawa", },
            {'ethnicity':"Tagakaulo", },
            {'ethnicity':"Tagalog", },
            {'ethnicity':"Tagbanwa", },
            {'ethnicity':"Talaandig", },
            {'ethnicity':"Tasaday", },
            {'ethnicity':"Tau't Bato", },
            {'ethnicity':"Tausug", },
            {'ethnicity':"Tawbuid", },
            {'ethnicity':"Ternateño", },
            {'ethnicity':"Tiruray", },
            {'ethnicity':"Waray", },
            {'ethnicity':"Yakan", },
            {'ethnicity':"Yogad", },
            {'ethnicity':"Zamboangueño", },
            {'ethnicity':"Others", },
        ]
        for row in rows:
            obj, created = Ethnicity.objects.update_or_create(ethnicity=row['ethnicity'], defaults=row)
    
        # Create Source of Commission
        rows = [
            {'source':"RA 11709 (PMA)", },
            {'source':"RA 11709 (USMA)", },
            {'source':"RA 11709 (USNA)", },
            {'source':"RA 11709 (USAFA)", },
            {'source':"RA 11709 (ROKMA)", },
            {'source':"RA 11709 (ROKNA)", },
            {'source':"RA 11709 (ROKAFA)", },
            {'source':"RA 11709 (ADFA)", },
            {'source':"RA 11709 (JNDA)", },
            {'source':"RA 11709 (Indian Military Academy)", },
            {'source':"RA 11709 (Indian Naval Academy)", },
            {'source':"RA 11709 (SAFTI Military Institute-SINGAPORE)", },
            {'source':"RA 11709 (ROYAL MILITARY COLLEGE-CANADA)", },
            {'source':"RA 11709 (Royal Military Academy Sandhurst-UK)", },
            {'source':"RA 11709 (Modular Initial Officers Training Course-UK)", },
            {'source':"RA 11709 (PAOCC)", },
            {'source':"RA 11709 (PNOCC)", },
            {'source':"RA 11709 (PAFOCC)", },
            {'source':"RA 11709 (PMMA)", },
            {'source':"RA 11709 (POTC)", },
            {'source':"RA 7077 (PAOCC)", },
            {'source':"RA 7077 (PNOCC)", },
            {'source':"RA 7077 (PAFOCC)", },
            {'source':"RA 7077 (PMMA)", },
            {'source':"RA 7077 (POTC)", },
            {'source':"RA 718-COMBAT COMMISSION", },
            {'source':"DIRECT COMMISSION", },
            {'source':"REGULAR ENLISTMENT", },
            {'source':"DIRECT ENLISTMENT", },
            {'source':"SPECIAL ENLISTMENT", },
            {'source':"DRAFTEE/ TRAINEE", },
            {'source':"SPECIAL ENLISTMENT", },
            {'source':"DRAFTEE/ TRAINEE", },
        ]
        for row in rows:
            obj, created = Source.objects.update_or_create(source=row['source'], defaults=row)
            
        # Create APE Profile
        rows = [
            {'profile':"P-1", },
            {'profile':"P-2", },
            {'profile':"P-2 (TEMPORARY)", },
            {'profile':"P-2 (PERMANENT)", },
            {'profile':"P-3 (TEMPORARY)", },
            {'profile':"P-3 (PERMANENT)", },
            {'profile':"P-4 (TEMPORARY)", },
            {'profile':"P-4 (PERMANENT)", },
        ]
        for row in rows:
            obj, created = APEProfile.objects.update_or_create(profile=row['profile'], defaults=row)

        # Create PFT Purpose
        rows = [
            {'purpose':"Promotion", },
            {'purpose':"Schooling", },
            {'purpose':"Deployment", },
            {'purpose':"Enlistment/Reenlistment", },
            {'purpose':"Commission", },
            {'purpose':"Security of Tenure (SOT)", },
            {'purpose':"Expiration of Term of Active Duty (ETAD)", },
        ]
        for row in rows:
            obj, created = PFTPurpose.objects.update_or_create(purpose=row['purpose'], defaults=row)
        
        # Create PFT Remarks
        rows = [
            {'remarks':'PASSED', },
            {'remarks':'FAILED', },
        ]
        for row in rows:
            obj, created = PFTRemarks.objects.update_or_create(remarks=row['remarks'], defaults=row)
        
        # Create Relationship
        rows = [
            {'relationship':"Father", },
            {'relationship':"Mother", },
            {'relationship':"Husband", },
            {'relationship':"Wife", },
            {'relationship':"Daughter", },
            {'relationship':"Son", },
            {'relationship':"Adopted Daughter", },
            {'relationship':"Adopted Son", },
        ]
        for row in rows:
            obj, created = Relationship.objects.update_or_create(relationship=row['relationship'], defaults=row)
        
        # Create Marital Status
        rows = [
            {'marital_status':"SINGLE", },
            {'marital_status':"MARRIED", },
            {'marital_status':"SEPARATED", },
            {'marital_status':"WIDOWED", },
        ]
        for row in rows:
            obj, created = MaritalStatus.objects.update_or_create(marital_status=row['marital_status'], defaults=row)
        
        # Create Designation
        excel_file = os.path.join(settings.MEDIA_ROOT, 'seed_data.xlsx')
        if not os.path.exists(excel_file):
            self.stdout.write(self.style.ERROR(f'File not found: {excel_file}'))
            return
        df = pd.read_excel(excel_file, sheet_name='Designations')
        rows = []
        
        for index, row in df.iterrows():
            designation = row['designation']
            category = row['category'] if pd.notna(row['category']) else None            
            obj, created = Designation.objects.update_or_create(designation=designation, defaults={'category': category,})
        
        # Create Courses
        excel_file = os.path.join(settings.MEDIA_ROOT, 'seed_data.xlsx')
        if not os.path.exists(excel_file):
            self.stdout.write(self.style.ERROR(f'File not found: {excel_file}'))
            return
        df = pd.read_excel(excel_file, sheet_name='Courses')
        rows = []
        
        for index, row in df.iterrows():
            course = row['course']
            category = row['category'] if pd.notna(row['category']) else None            
            description = row['description'] if pd.notna(row['description']) else None            
            obj, created = Course.objects.update_or_create(course=course, defaults={'category': category, 'description': description,})
        
        # Create Award Types
        excel_file = os.path.join(settings.MEDIA_ROOT, 'seed_data.xlsx')
        if not os.path.exists(excel_file):
            self.stdout.write(self.style.ERROR(f'File not found: {excel_file}'))
            return
        df = pd.read_excel(excel_file, sheet_name='Awards')
        rows = []
        
        for index, row in df.iterrows():
            type = row['type']           
            obj, created = AwardType.objects.update_or_create(type=type, defaults={})
        
        # Create Service Categories
        excel_file = os.path.join(settings.MEDIA_ROOT, 'seed_data.xlsx')
        if not os.path.exists(excel_file):
            self.stdout.write(self.style.ERROR(f'File not found: {excel_file}'))
            return
        df = pd.read_excel(excel_file, sheet_name='Statement of Service')
        rows = []
        
        for index, row in df.iterrows():
            category = row['category']           
            obj, created = ServiceCategory.objects.update_or_create(category=category, defaults={})

        # Create Options
        rows = [
            {'app_name':'Ingtegrated Summary of Information Management System', 'app_brand':'ISOIMS', 'app_description':'', 'app_logo':'logo/default-logo.png', 'theme':'dark', 'theme_color':'navy', 'upload_max_size':'5120'},
        ]

        for row in rows:
            obj, created = Option.objects.update_or_create(
                app_brand=row['app_brand'], defaults=row
            )
            
        self.stdout.write(self.style.SUCCESS('Successfully seeded the database with data'))
