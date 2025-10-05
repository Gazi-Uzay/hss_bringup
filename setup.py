# hss_bringup/setup.py
from setuptools import setup
from glob import glob

package_name = 'hss_bringup'

def files_if_exist(pattern):
    m = glob(pattern)
    return m if m else []

setup(
    name=package_name,
    version='0.0.0',
    packages=[],  # <— Python modülü yok
    data_files=[
        ('share/ament_index/resource_index/packages', [f'resource/{package_name}']),
        (f'share/{package_name}', ['package.xml']),
        (f'share/{package_name}/launch', files_if_exist('launch/*.launch.py') + files_if_exist('launch/*.py')),
        (f'share/{package_name}/config', files_if_exist('config/*')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='user',
    maintainer_email='tayfurcnr@gmail.com',
    description='Bringup for HSS system',
    license='Apache-2.0',
)
