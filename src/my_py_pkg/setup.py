from setuptools import find_packages, setup

package_name = 'my_py_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='samet',
    maintainer_email='samet@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
        "add_two_ints_server = my_py_pkg.add_two_ints_server:main",
        "add_two_ints_client_no_oop = my_py_pkg.add_two_ints_client_no_oop:main",
        "add_two_ints_client = my_py_pkg.add_two_ints_client:main",
        "temperature_sensor = my_py_pkg.temperature_sensor:main",
        "temperature_monitor = my_py_pkg.temperature_monitor:main",
        "number_publisher = my_py_pkg.number_publisher:main",
        "counter_manager = my_py_pkg.counter_manager:main",
        "counter_display = my_py_pkg.counter_display:main",
        "reset_client = my_py_pkg.reset_client:main",
        "dragon_controller = my_py_pkg.dragon_controller:main",
        "order_client = my_py_pkg.order_client:main",
        "warehouse_controller = my_py_pkg.warehouse_controller:main",
        "warehouse_gui = my_py_pkg.warehouse_gui:main",
        ],
    },
)
