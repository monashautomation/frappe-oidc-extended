import re

from setuptools import setup, find_packages

with open("requirements.txt") as f:
	install_requires = [
		line.strip() for line in open("requirements.txt").read().splitlines()
		if line.strip() and not line.strip().startswith("#")
	]

# Read __version__ from the file instead of importing the package: isolated builds (pip, uv) don't
# have this folder on the import path, so the import failed and broke the CRM image build.
with open("oidc_extended/__init__.py") as f:
	version = re.search(r"__version__\s*=\s*['\"]([^'\"]+)['\"]", f.read()).group(1)

setup(
	name="oidc_extended",
	version=version,
	description="An extension to the ERPNext Social Login authentication method (OIDC) that incorporates new features designed to meet the needs of enterprises. Created by Mohammed Noureldin, modified by David Phi.",
	author="David Phi",
	author_email="systems.automation@monash.edu",
	packages=find_packages(),
	zip_safe=False,
	include_package_data=True,
	install_requires=install_requires
)
