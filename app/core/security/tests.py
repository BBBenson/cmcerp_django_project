from config.wsgi import *
from core.clinic.models import *
from core.security.models import *
from django.contrib.contenttypes.models import ContentType
from django.contrib.auth.models import Permission
from core.user.models import *
from core.homepage.models import *


def search_content_type(name):
    for i in ContentType.objects.all():
        if i.name.lower() == name.lower():
            return i
    return None


# dashboard
dashboard = Dashboard()
dashboard.name = 'Pegasus S.A.'
dashboard.system_name = 'Pegasus S.A.'
dashboard.icon = 'fas fa-paw'
dashboard.layout = 1
dashboard.card = 'card-primary'
dashboard.navbar = 'navbar-dark navbar-primary'
dashboard.brand_logo = ''
dashboard.sidebar = 'sidebar-dark-primary'
dashboard.save()

# Mainpage
mainpage = Mainpage()
mainpage.name = 'Patitas Ajenas Veterinary'
mainpage.proprietor = 'William Jair Dávila Vargas'
mainpage.desc = 'We offer you the best service and the most advanced medical and surgical techniques for your pet.'
mainpage.with_us = 'We are a company dedicated to pet care, in the market since 2006, working for the well-being of every pet.'
mainpage.mission = 'To offer well-being to each of our pets, so that their families understand the duties and rights that pets have from the moment they become part of their lives. Our team shares values and ethical principles of respect, responsibility, and commitment, exceeding our clients’ expectations and delivering quality and satisfaction in our services.'
mainpage.vision = 'To be a solid company, a leader in providing the best quality and professionalism in veterinary medical services, with an emphasis on companion animals. Our social commitment is to improve the quality of life of families through the care of our patients’ health, with excellent technology and a highly qualified medical team with continuous education and capacity.'
mainpage.about_us = 'To provide pets with quality care through comprehensive products and services, satisfying the needs of our clients.'
mainpage.phone = '042977552'
mainpage.mobile = '0979014552'
mainpage.address = 'Av. De la Prensa N70-174 and Gustavo Lemos'
mainpage.email = 'williamjair94@hotmail.com'
mainpage.coordinates = '-2.1327665,-79.5912141'
mainpage.about_youtube = 'https://www.youtube.com/watch?v=jDDaplaOz7Q'
mainpage.horary = 'Monday to Friday from 10:30 AM - 5:00 PM'
mainpage.save()

SocialNetworks(css='twitter', url='https://twitter.com/', icon='fab fa-twitter', state=True).save()
SocialNetworks(css='facebook', url='https://facebook.com/', icon='fab fa-facebook-f', state=True).save()
SocialNetworks(css='instagram', url='https://instagram.com/', icon='fab fa-instagram', state=True).save()
SocialNetworks(css='skype', url='https://skype.com/', icon='fab fa-skype', state=True).save()
SocialNetworks(css='linkedin', url='https://linkedin.com/', icon='fab fa-linkedin-in', state=True).save()

# module type

module = Module()
module.name = 'Change password'
module.url = '/user/admin/update/password/'
module.is_active = True
module.is_vertical = False
module.is_visible = True
module.icon = 'fas fa-key'
module.description = 'Allows you to change your account password'
module.save()
print('inserted {}'.format(module.name))

module = Module()
module.name = 'Edit profile'
module.url = '/user/admin/update/profile/'
module.is_active = True
module.is_vertical = False
module.is_visible = True
module.icon = 'fas fa-user'
module.description = 'Allows you to change your account information'
module.save()
print('inserted {}'.format(module.name))

module = Module()
module.name = 'Edit profile'
module.url = '/clinic/client/update/profile/'
module.is_active = True
module.is_vertical = False
module.is_visible = True
module.icon = 'fas fa-user'
module.description = 'Allows you to change your account information'
module.save()
print('inserted {}'.format(module.name))

module = Module()
module.name = 'Edit profile'
module.url = '/clinic/employee/update/profile/'
module.is_active = True
module.is_vertical = False
module.is_visible = True
module.icon = 'fas fa-user'
module.description = 'Allows you to change your account information'
module.save()
print('inserted {}'.format(module.name))

module = Module()
module.name = 'Pets'
module.url = '/clinic/mascots/client/'
module.is_active = True
module.is_vertical = False
module.is_visible = True
module.icon = 'fas fa-bone'
module.description = 'Allows you to manage the pets in the system'
module.save()
print('inserted {}'.format(module.name))

module = Module()
module.name = 'Medical History'
module.url = '/clinic/historial/medical/client/'
module.is_active = True
module.is_vertical = False
module.is_visible = True
module.icon = 'fas fa-first-aid'
module.description = 'Allows you to manage the pets’ medical histories'
module.save()
print('inserted {}'.format(module.name))

module = Module()
module.name = 'Sales'
module.url = '/clinic/sale/client/'
module.is_active = True
module.is_vertical = False
module.is_visible = True
module.icon = 'fas fa-shopping-cart'
module.description = 'Allows you to manage the veterinary sales'
module.save()
print('inserted {}'.format(module.name))

type = ModuleType()
type.name = 'Security'
type.icon = 'fas fa-lock'
type.save()
print('inserted {}'.format(type.name))

module = Module()
module.moduletype_id = 1
module.name = 'Module Types'
module.url = '/security/module/type/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-door-open'
module.description = 'Allows you to manage the system’s module types'
module.save()
for p in Permission.objects.filter(content_type__model=ModuleType._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 1
module.name = 'Modules'
module.url = '/security/module/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-th-large'
module.description = 'Allows you to manage the system modules'
module.save()
for p in Permission.objects.filter(content_type__model=Module._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 1
module.name = 'Groups'
module.url = '/security/group/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-users'
module.description = 'Allows you to manage the system user groups'
module.save()
for p in Permission.objects.filter(content_type__model=Group._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 1
module.name = 'Backups'
module.url = '/security/database/backups/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-database'
module.description = 'Allows you to manage database backups'
module.save()
for p in Permission.objects.filter(content_type__model=DatabaseBackups._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 1
module.name = 'Dashboard Config'
module.url = '/security/dashboard/update/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-tools'
module.description = 'Allows you to configure template data'
module.save()
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 1
module.name = 'Access'
module.url = '/security/access/users/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-user-secret'
module.description = 'Allows you to manage user access'
module.save()
for p in Permission.objects.filter(content_type__model=AccessUsers._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

type = ModuleType()
type.name = 'Users'
type.icon = 'fas fa-users'
type.save()
print('inserted {}'.format(type.name))

module = Module()
module.moduletype_id = 2
module.name = 'Administrators'
module.url = '/user/admin/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-user'
module.description = 'Allows you to manage system administrators'
module.save()
for p in Permission.objects.filter(content_type__model=User._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 2
module.name = 'Professions'
module.url = '/clinic/profession/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-user-md'
module.description = 'Allows you to manage employee professions'
module.save()
for p in Permission.objects.filter(content_type__model=Profession._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

type = ModuleType()
type.name = 'Website'
type.icon = 'fas fa-house-damage'
type.save()
print('inserted {}'.format(type.name))

module = Module()
module.moduletype_id = 3
module.name = 'Information'
module.url = '/mainpage/update/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-home'
module.description = 'Allows you to manage the main page information'
module.save()
for p in Permission.objects.filter(content_type__model=Mainpage._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 3
module.name = 'News'
module.url = '/homepage/news/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'far fa-newspaper'
module.description = 'Allows you to manage dashboard news'
module.save()
for p in Permission.objects.filter(content_type__model=News._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 3
module.name = 'Videos'
module.url = '/homepage/videos/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-photo-video'
module.description = 'Allows you to manage dashboard videos'
module.save()
for p in Permission.objects.filter(content_type__model=Videos._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 3
module.name = 'Social Networks'
module.url = '/homepage/socialnetworks/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'far fa-thumbs-up'
module.description = 'Allows you to manage the page’s social networks'
module.save()
for p in Permission.objects.filter(content_type__model=SocialNetworks._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 3
module.name = 'Departments'
module.url = '/homepage/departments/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-city'
module.description = 'Allows you to manage the page’s departments'
module.save()
for p in Permission.objects.filter(content_type__model=Departments._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 3
module.name = 'Services'
module.url = '/homepage/services/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-atlas'
module.description = 'Allows you to manage the page’s services'
module.save()
for p in Permission.objects.filter(content_type__model=Services._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 3
module.name = 'Statistics'
module.url = '/homepage/statistics/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fab fa-stack-overflow'
module.description = 'Allows you to manage the page’s statistics'
module.save()
for p in Permission.objects.filter(content_type__model=Statistics._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 3
module.name = 'Frequently Asked Questions'
module.url = '/homepage/freqquestions/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-question-circle'
module.description = 'Allows you to manage the page’s frequently asked questions'
module.save()
for p in Permission.objects.filter(content_type__model=FreqQuestions._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 3
module.name = 'Testimonials'
module.url = '/homepage/testimonials/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-comment-alt'
module.description = 'Allows you to manage the page’s testimonials'
module.save()
for p in Permission.objects.filter(content_type__model=Testimonials._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 3
module.name = 'Gallery'
module.url = '/homepage/gallery/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-file-image'
module.description = 'Allows you to manage the page’s images'
module.save()
for p in Permission.objects.filter(content_type__model=Gallery._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 3
module.name = 'Doctors'
module.url = '/homepage/team/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-users-cog'
module.description = 'Allows you to manage the page’s doctors'
module.save()
for p in Permission.objects.filter(content_type__model=Team._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 3
module.name = 'Comments'
module.url = '/homepage/comments/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-envelope'
module.description = 'Allows you to manage the page’s comments'
module.save()
for p in Permission.objects.filter(content_type__model=Comments._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 3
module.name = 'Qualities'
module.url = '/homepage/qualities/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-folder-open'
module.description = 'Allows you to manage the page’s qualities'
module.save()
for p in Permission.objects.filter(content_type__model=Qualities._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

type = ModuleType()
type.name = 'Veterinary'
type.icon = 'fas fa-hospital'
type.save()
print('inserted {}'.format(type.name))

module = Module()
module.moduletype_id = 4
module.name = 'Clients'
module.url = '/clinic/client/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-male'
module.description = 'Allows you to manage the system clients'
module.save()
for p in Permission.objects.filter(content_type__model=Client._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 4
module.name = 'Medical Parameters'
module.url = '/clinic/medical/parameters/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-mortar-pestle'
module.description = 'Allows you to manage the system’s medical parameters'
module.save()
for p in Permission.objects.filter(content_type__model=MedicalParameters._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 4
module.name = 'Types'
module.url = '/clinic/type/pet/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-folder'
module.description = 'Allows you to manage the system’s animal types'
module.save()
for p in Permission.objects.filter(content_type__model=TypePet._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 4
module.name = 'Breeds'
module.url = '/clinic/breed/pet/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-folder-open'
module.description = 'Allows you to manage the system’s pet breeds'
module.save()
for p in Permission.objects.filter(content_type__model=BreedPet._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 4
module.name = 'Pets'
module.url = '/clinic/mascots/admin/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-bone'
module.description = 'Allows you to manage the pets in the system'
module.save()
for p in Permission.objects.filter(content_type__model=Mascots._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 4
module.name = 'Medical History'
module.url = '/clinic/historial/medical/admin/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-first-aid'
module.description = 'Allows you to manage the pets’ medical histories'
module.save()
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 4
module.name = 'Colors'
module.url = '/clinic/color/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-file-medical'
module.description = 'Allows you to manage the system colors'
module.save()
for p in Permission.objects.filter(content_type__model=Color._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 4
module.name = 'Sales'
module.url = '/clinic/sale/admin/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-shopping-cart'
module.description = 'Allows you to manage the veterinary sales'
module.save()
for p in Permission.objects.filter(content_type__model=Sale._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

module = Module()
module.name = 'Sales'
module.url = '/clinic/sale/employee/'
module.is_active = True
module.is_vertical = False
module.is_visible = True
module.icon = 'fas fa-shopping-cart'
module.description = 'Allows you to manage the veterinary sales'
module.save()
for p in Permission.objects.filter(content_type__model=Sale._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

type = ModuleType()
type.name = 'Warehouse'
type.icon = 'fas fa-boxes'
type.save()
print('inserted {}'.format(type.name))

module = Module()
module.moduletype_id = 5
module.name = 'Providers'
module.url = '/clinic/provider/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-truck-loading'
module.description = 'Allows you to manage providers for purchases'
module.save()
for p in Permission.objects.filter(content_type__model=Provider._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 5
module.name = 'Product Types'
module.url = '/erp/product/type/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fab fa-linode'
module.description = 'Allows you to manage the product line'
module.save()
for p in Permission.objects.filter(content_type__model=ProductType._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 5
module.name = 'Products'
module.url = '/clinic/product/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-box-open'
module.description = 'Allows you to manage the system products'
module.save()
for p in Permission.objects.filter(content_type__model=Product._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 5
module.name = 'Purchases'
module.url = '/clinic/purchase/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-vote-yea'
module.description = 'Allows you to manage the system purchases'
module.save()
for p in Permission.objects.filter(content_type__model=Purchase._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

type = ModuleType()
type.name = 'Reports'
type.icon = 'fas fa-chart-pie'
type.save()
print('inserted {}'.format(type.name))

module = Module()
module.moduletype_id = 6
module.name = 'Sales'
module.url = '/reports/sale/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-chart-bar'
module.description = 'Allows you to view sales reports'
module.save()
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 6
module.name = 'Purchases'
module.url = '/reports/purchase/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-chart-bar'
module.description = 'Allows you to view purchase reports'
module.save()
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 6
module.name = 'Medical Histories'
module.url = '/reports/historial/medical/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-chart-bar'
module.description = 'Allows you to view medical history reports'
module.save()
print('inserted {}'.format(module.name))

type = ModuleType()
type.name = 'Location'
type.icon = 'fas fa-street-view'
type.save()
print('inserted {}'.format(type.name))

module = Module()
module.moduletype_id = 7
module.name = 'Countries'
module.url = '/clinic/country/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-globe-europe'
module.description = 'Allows you to manage countries'
module.save()
for p in Permission.objects.filter(content_type__model=Country._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 7
module.name = 'Provinces'
module.url = '/clinic/province/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-globe'
module.description = 'Allows you to manage system provinces'
module.save()
for p in Permission.objects.filter(content_type__model=Province._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 7
module.name = 'Cantons'
module.url = '/clinic/canton/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-globe-americas'
module.description = 'Allows you to manage system cantons'
module.save()
for p in Permission.objects.filter(content_type__model=Canton._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 7
module.name = 'Parishes'
module.url = '/clinic/parish/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-search-location'
module.description = 'Allows you to manage system parishes'
module.save()
for p in Permission.objects.filter(content_type__model=Parish._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

module = Module()
module.moduletype_id = 2
module.name = 'Employees'
module.url = '/clinic/employee/'
module.is_active = True
module.is_vertical = True
module.is_visible = True
module.icon = 'fas fa-male'
module.description = 'Allows you to manage system employees'
module.save()
for p in Permission.objects.filter(content_type__model=Employee._meta.label.split('.')[1].lower()):
    module.permits.add(p)
print('inserted {}'.format(module.name))

# group
group = Group()
group.name = 'Administrator'
group.save()
print('inserted {}'.format(group.name))
notsearch = [
    '/clinic/mascots/client/',
    '/clinic/historial/medical/client/',
    '/clinic/sale/client/',
    '/clinic/sale/employee/',
    '/clinic/client/update/profile/',
    '/clinic/employee/update/profile/',
]
for m in Module.objects.filter().exclude(
        url__in=notsearch):
    gm = GroupModule()
    gm.module = m
    gm.group = group
    gm.save()
    for perm in m.permits.all():
        group.permissions.add(perm)
        grouppermission = GroupPermission()
        grouppermission.module_id = m.id
        grouppermission.group_id = group.id
        grouppermission.permission_id = perm.id
        grouppermission.save()

# client
group = Group()
group.name = 'Client'
group.save()
print('inserted {}'.format(group.name))
search = [
    '/clinic/mascots/client/',
    '/user/admin/update/password/',
    '/clinic/historial/medical/client/',
    '/clinic/sale/client/',
    '/clinic/client/update/profile/',
]
for m in Module.objects.filter(url__in=search):
    gm = GroupModule()
    gm.module = m
    gm.group = group
    gm.save()

group = Group()
group.name = 'Employee'
group.save()
print('inserted {}'.format(group.name))
search = [
    '/clinic/sale/employee/',
    '/user/admin/update/password/',
    '/clinic/employee/update/profile/',
]
for m in Module.objects.filter(url__in=search):
    gm = GroupModule()
    gm.module = m
    gm.group = group
    gm.save()

# user
u = User()
u.first_name = 'Benson Twumasi'
u.last_name = 'Appiah A'
u.username = 'admin'
u.dni = '0928363993'
u.email = 'bbbenson26@gmail.com'
u.is_active = True
u.is_superuser = True
u.is_staff = True
u.set_password('admin@1234')
u.save()

group = Group.objects.get(pk=1)
u.groups.add(group)