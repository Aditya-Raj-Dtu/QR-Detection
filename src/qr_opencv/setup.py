from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'qr_opencv'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),

        ('share/' + package_name, ['package.xml']),


        (os.path.join('share', package_name, 'launch'),
            glob('launch/*.launch.py')),

        (os.path.join('share', package_name, 'rviz'),
            glob('rviz/*.rviz')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='aditya',
    maintainer_email='adityadtu06@gmail.com',
    description='QR detection and ROS2 image publisher',
    license='Apache-2.0',
    extras_require={
        'test': ['pytest'],
    },
    entry_points={
        'console_scripts': [
            'Qpublish = qr_opencv.QRpub:main',
            'Qsubscribe = qr_opencv.QRsub:main',
            'Qtext= qr_opencv.String_data:main',
            'Qp2ublish=qr_opencv.QRpub2:main',
        ],
    },
)

