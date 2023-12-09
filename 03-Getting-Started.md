⚠Warning

Some of SWANe analyses can be expensive in terms of resources, expecially with high resolution series.

We suggest to use a PC with at least a 4-Core CPU and 8 GB RAM.

 ![Shape142](RackMultipart20231204-1-abwxnz_html_6bcff895084d6d6c.gif)

**Ubuntu**

SWANe is developed and optimized for **Ubuntu \> 20.XX**.

Other Linux Distros with the required dependencies can run SWANe, but this guide will only cover the Distros specified above.

**macOS**

SWANe is developed and optimized for **macOS \> 12.5.XX**.

⚠Warning

Installing some of these dependencies can be tricky. If you are unfamiliar with Mac or Linux operating systems, we recommend you to read the Dependency Installation Guides section for a complete installation guide.

 ![Shape143](RackMultipart20231204-1-abwxnz_html_89bdeeff9b524d3a.gif)

## Mandatory Dependencies

| **Software** | **Minimum Version** | **Recommended Version** | **Official Installation Guide** |
| --- | --- | --- | --- |
| [python](https://www.python.org/) | [3.7](https://www.python.org/downloads/) | [3.10](https://www.python.org/downloads/) |   |
| [dcm2niix](https://github.com/rordenlab/dcm2niix) | [1.0.202111006](https://github.com/rordenlab/dcm2niix/tree/v1.0.20211006) | [1.0.20220720](https://github.com/rordenlab/dcm2niix/tree/v1.0.20220720) | [Link](https://github.com/rordenlab/dcm2niix#install) |
| [fsl](https://fsl.fmrib.ox.ac.uk/fsl/fslwiki/) | [6.0.0](https://fsl.fmrib.ox.ac.uk/fsl/fslwiki/FslInstallation) | [6.0.6](https://fsl.fmrib.ox.ac.uk/fsl/fslwiki/FslInstallation) | [Link](https://fsl.fmrib.ox.ac.uk/fsl/fslwiki/FslInstallation#Installing_FSL) |

## Optional Dependencies

| **Software** | **Minimum Version** | **Recommended Version** | **Official Installation Guide** |
| --- | --- | --- | --- |
| [FreeSurfer](https://surfer.nmr.mgh.harvard.edu/) | [7.0.0](https://github.com/freesurfer/freesurfer/tree/v7.0.0) | [7.3.2](https://github.com/freesurfer/freesurfer/tree/v7.3.2) | [Linux](https://surfer.nmr.mgh.harvard.edu/fswiki/FS7_linux) - [macOS](https://surfer.nmr.mgh.harvard.edu/fswiki/FS7_mac) |
| [3D Slicer](https://www.slicer.org/) | [5.0.0](https://www.slicer.org/wiki/Documentation/Nightly/FAQ/General#Where_can_I_download_Slicer.3F) | [5.2.1](https://www.slicer.org/wiki/Documentation/Nightly/FAQ/General#Where_can_I_download_Slicer.3F) | [Linux](https://slicer.readthedocs.io/en/latest/user_guide/getting_started.html#linux) - [macOS](https://slicer.readthedocs.io/en/latest/user_guide/getting_started.html#mac) |
| [graphviz](https://graphviz.org/) | [0.2.0](https://github.com/graphp/graphviz/tree/v0.2.0) | [0.2.2](https://github.com/graphp/graphviz/tree/v0.2.2) | [Linux](https://graphviz.org/download/#linux) - [macOS](https://graphviz.org/download/#mac) |

## Python Packages

SWANe uses the following Python Packages:

- Networkx \< 3.0;
- Nipype;
- Pyside6;
- Pydicom;
- Configparser;
- Psutil;
- Pyshortcuts;
- Matplotlib;
- Nibabel.

ⓘInfo

In case your environment lacks some of the above packages in the required version, SWANe will install them for you during its installation run.

 ![Shape144](RackMultipart20231204-1-abwxnz_html_676ed2ed019dc318.gif)

## Package/Software Installation Order

Below the recommend software/package installation order to make sure SWANe works properly:

- Python;
- Pip;
- Dcm2niix;
- FSL;
- FreeSurfer;
- Matlab Runtime;
- 3D Slicer;
- Graphviz;
- SWANe.

## Dependencies Installation Guides

Below some brief guides to help the User to install all the mandatory and optional dependencies of SWANe.

ⓘInfo

Each one of these dependencies are free and some of them are open-source.

That means that there is rarely an assistance service to resolve the issues that can occur using the softwares.

By the way it's always possible to find help and clarifications on the websites, official documentations and forums of the dependencies developing communities.

 ![Shape145](RackMultipart20231204-1-abwxnz_html_9c7699475a98ca1a.gif)

### Python

[Python](https://www.python.org/doc/essays/blurb/) is an interpreted, object-oriented, high-level programming language with dynamic semantics.

It is the main dependency of SWANe, required from both SWANe software and most of its direct dependencies that simply can't be executed without it.

Before trying to install Python3, check your Python Version on a terminal window, launching the following command:

$ python3 --version

Python 3.9.6

 ![Shape146](RackMultipart20231204-1-abwxnz_html_d8dcaa49c5eaad7b.gif)

If Python3 is missing or its version is \< 3.7, install Python3.10 following the instructions below:

**Ubuntu –** [**External Full Guide**](https://realpython.com/installing-python/#how-to-install-python-on-linux)

$ sudo apt update

$ sudo apt install python3.10 python3-pip

 ![Shape147](RackMultipart20231204-1-abwxnz_html_d8dcaa49c5eaad7b.gif)

**macOS –** [**External Full Guide**](https://realpython.com/installing-python/#how-to-install-python-on-macos)

Download the installer from this [link](https://www.python.org/downloads/macos/) and launch it.

### PIP

[PIP](https://pip.pypa.io/en/stable/) is the most common package installer for Python.

A lot of Python libraries and softwares, such as SWANe, are published on PIP.

After the installation of Python3, PIP can be installed following the [official guide](https://pip.pypa.io/en/stable/installation/) by launching the following command on terminal window:

$ python3 -m ensurepip --upgrade

 ![Shape148](RackMultipart20231204-1-abwxnz_html_401d51ec547ca745.gif)

### Dmc2niix

[Dcm2niix](https://github.com/rordenlab/dcm2niix)[2] is designed to convert neuroimaging data from the DICOM format to the Nifti format.

Many scientific tools expect medical images to be stored in the Nifti format, much simplier than the DICOM format. That's why dcm2niix is one of the mandatory dependencies of SWANe.

**Ubuntu –** [**Official Guide**](/Users/annaelisabettavaudano/Downloads/Ubuntu)

On a terminal window launch the following command:

$ sudo apt install dcm2niix

 ![Shape149](RackMultipart20231204-1-abwxnz_html_4d1051a4bd8619ec.gif)

**macOS –** [**Official Guide**](https://github.com/rordenlab/dcm2niix#:~:text=cmake%20pkg%2Dconfig-,MacOS,-%3A%20brew%20install)

On a terminal window launch the following command:

$ sudo port install dcm2niix

 ![Shape150](RackMultipart20231204-1-abwxnz_html_4d1051a4bd8619ec.gif)

If you have difficulty installing dcm2niix via Port, you can download and execute the latest Mac Package Installer (.pkg file) from the official [GitHub Releases](https://github.com/rordenlab/dcm2niix/releases) webpage.

### FSL

[FSL](https://fsl.fmrib.ox.ac.uk/fsl/fslwiki/FSL)[4] is a comprehensive library of analysis tools for FMRI, MRI and DTI brain imaging data.

It's one of the mandatory dependencies of SWANe.

⚠Warning

FSL is a heavy software, the installation could take time.

Some of the oldest 6.0.5.X versions encounter issues with the Robust parameter. To avoid them, please install the recommended FSL version (6.0.6).

 ![Shape151](RackMultipart20231204-1-abwxnz_html_e504e04e9a3413bc.gif)

**Ubuntu –** [**Official Guide**](https://fsl.fmrib.ox.ac.uk/fsl/fslwiki/FslInstallation#Installing_FSL)

Download the installer script from this [link](http://fsl.fmrib.ox.ac.uk/fsldownloads), open a terminal window and launch the following command:

$ cd ~/Downloads

$ python3 fslinstaller.py

 ![Shape152](RackMultipart20231204-1-abwxnz_html_d8dcaa49c5eaad7b.gif)

Logout and login to start using FSL.

**macOS –** [**Official Guide**](https://fsl.fmrib.ox.ac.uk/fsl/fslwiki/FslInstallation#Installing_FSL)

Download the installer script from this [link](http://fsl.fmrib.ox.ac.uk/fsldownloads), open a terminal-window and launch the following command:

$ cd ~/Downloads

$ python3 fslinstaller.py

 ![Shape153](RackMultipart20231204-1-abwxnz_html_d8dcaa49c5eaad7b.gif)

Logout and login to start using FSL.

### FreeSurfer

[FreeSurfer](https://surfer.nmr.mgh.harvard.edu/fswiki/FreeSurferWiki)[3] is a software package for the analysis and visualization of structural and functional neuroimaging data from cross-sectional or longitudinal studies.

If FreeSurfer is available on your system, SWANe can run recon-all cortical reconstruction process.

Download the right version from this [link](https://surfer.nmr.mgh.harvard.edu/fswiki/rel7downloads) and follow the configuration instructions below.

**Ubuntu –** [**Official Guide**](https://surfer.nmr.mgh.harvard.edu/fswiki/FS7_linux#InstallationwiththeTarArchive)

We recommend you to install FreeSurfer using the Tar Archive. Download Ubuntu tar archive from [here](https://surfer.nmr.mgh.harvard.edu/fswiki/rel7downloads) , copy it in your home folder and extract it with the following commands (change the file name with your actual downloaded file):

$ cd $HOME

$ tar -v -zxpf freesurfer-linux-ubuntu22\_amd64-7.3.2.tar.gz

 ![Shape154](RackMultipart20231204-1-abwxnz_html_b64f853879c8f0bc.gif)

Remember to save the path configuration of FreeSurfer in your user terminal .profile.

⚠Warning

By default, the Ubuntu hidden profile file is **$HOME/.profile**. If you are using another shell, just apply these configurations in the relative profile configuration file.

Check this [guide](https://surfer.nmr.mgh.harvard.edu/fswiki/LinuxInstall) for further details.

 ![Shape155](RackMultipart20231204-1-abwxnz_html_c8db4eaa09e44d83.gif)

Open it with a text editor (by default, macOS uses  **GNOME Text Editor** ) and follow the example below, replacing the path with your current FreeSurfer local path. By default it should be something like **/home/freesurfer** , which should contain a **SetUpFreeSurfer.sh** file:

**$HOME/.profile**

export FREESURFER\_HOME=$HOME/freesurfer

source $FREESURFER\_HOME/SetUpFreeSurfer.sh

 ![Shape156](RackMultipart20231204-1-abwxnz_html_2453d006bd286f1.gif)

⚠Warning

FreeSurfer configuration lines should be placed **BEFORE** FSL configuration lines.

 ![Shape157](RackMultipart20231204-1-abwxnz_html_82c8ee13c7f05e42.gif)

![](RackMultipart20231204-1-abwxnz_html_5d1068b4107e8a2e.png)

**Fig. 12 - Example of .profile configuration for FreeSurfer and FSL**

Logout and login to start using FreeSurfer.

**macOS –** [**Official Guide**](https://surfer.nmr.mgh.harvard.edu/fswiki/FS7_mac#UsingtheMacPackageInstaller)

We recommend you to install FreeSurfer using the Mac Package Installer found [here](https://surfer.nmr.mgh.harvard.edu/fswiki/rel7downloads). Just download and execute it.

Remember to save the path configuration of FreeSurfer in your user terminal profile.

⚠Warning

By default, the macOS hidden profile file is **$HOME/.zprofile**. If you are using another terminal, apply these configurations in the relative profile configuration file.

Check this [guide](https://surfer.nmr.mgh.harvard.edu/fswiki/MacOsInstall#SetupandConfiguration) for further details.

 ![Shape158](RackMultipart20231204-1-abwxnz_html_d19fec68c6bd456e.gif)

Open it with a text editor (by default, macOS uses  **Apple's TextEdit** ) and follow the example below, replacing the path with your current FreeSurfer local path ( **/Applications/freesurfer/{version-num}** , where {version-num} is the installed version from the official guide, containing the **SetUpFreeSurfer.sh** file):

**$HOME/.zprofile**

export FREESURFER\_HOME=/Applications/freesurfer/{version-num}

source $FREESURFER\_HOME/SetUpFreeSurfer.sh

 ![Shape159](RackMultipart20231204-1-abwxnz_html_b4e7c814f694eb29.gif)

⚠Warning

FreeSurfer configuration lines should be placed **BEFORE** FSL configuration lines.

 ![Shape160](RackMultipart20231204-1-abwxnz_html_82c8ee13c7f05e42.gif)Logout and login to start using FreeSurfer.

### Matlab Runtime for FreeSurfer

The MATLAB Runtime is a standalone set of shared libraries that enables the execution of compiled MATLAB applications or components.

If Matlab Runtime is installed in your system, SWANe can execute [FreeSurfer](https://surfer.nmr.mgh.harvard.edu/fswiki/HippocampalSubfieldsAndNucleiOfAmygdala) to produce an automated segmentation of the hippocampal substructures and the nuclei of the amygdala.

To check if MatlabRuntime is installed or get installation instructions, use this command on both Ubuntu and macOS:

$ checkMCR.sh

 ![Shape161](RackMultipart20231204-1-abwxnz_html_5acb2063ccbffdc6.gif)

The Matlab Runtime installer can be downloaded on the [official website](https://it.mathworks.com/products/compiler/matlab-runtime.html) of Mathworks.

We recommend you to download the R2019b version and install it.

Example of installation command:

$ fs\_install\_mcr R2019b

 ![Shape162](RackMultipart20231204-1-abwxnz_html_5acb2063ccbffdc6.gif)

### 3D Slicer

[3D Slicer](https://www.slicer.org/)[1] is a software for visualization, processing, segmentation, registration and analysis of medical, biomedical and other 3D images and meshes and for planning and navigating image-guided processes.

If Slicer is available, SWANe will export workflow outputs in a complete and ready-to-use multimodal scene and will generate 3D models to better visualization of analysis results.

Download the right version from this [link](https://download.slicer.org/), then follow the configuration instructions below.

**Ubuntu –** [**Official Guide**](https://slicer.readthedocs.io/en/latest/user_guide/getting_started.html#linux)

[Download](https://download.slicer.org/) and extract the Linux release (.tar.gz file). Execute Slicer from the application folder.

$ cd $HOME

$ tar -v -zxpf Slicer-5.2.2-linux-amd64.tar.gz

 ![Shape163](RackMultipart20231204-1-abwxnz_html_b64f853879c8f0bc.gif)

It may be necessary to install some additional packages depending on the Ubuntu version, launching these commands in a terminal window.

$ sudo apt install libpulse-dev libnss3 libglu1-mesa

$ sudo apt install --reinstall libxcb-xinerama0

 ![Shape164](RackMultipart20231204-1-abwxnz_html_d8dcaa49c5eaad7b.gif)

Install the **SlicerFreeSurfer** Extension.

⚠Warning

In some versions of 3D Slicer the Extension Manager seems to be bugged and does not allow searching for additional extensions. If you encounter a similar problem, just download the SlicerFreeSurfer Extension from the [Slicer Extensions Manager](https://extensions.slicer.org/view/SlicerFreeSurfer/31317/linux) and import it to your local 3D Slicer Extensions Manager.

 ![Shape165](RackMultipart20231204-1-abwxnz_html_14ed8b80a01bc152.gif)

**macOS –** [**Official Guide**](https://slicer.readthedocs.io/en/latest/user_guide/getting_started.html#mac)

[Download](https://download.slicer.org/) and open the macOS release.

Drag the Slicer application (Slicer.app) to a location of your choice (usually the Applications folder).

Install the **SlicerFreeSurfer** Extension.

![](RackMultipart20231204-1-abwxnz_html_47f4a42c67efed37.png)

**Fig. 13 - 3D Slicer Extension Manager**

![](RackMultipart20231204-1-abwxnz_html_e98e70c06a30d33d.png)

**Fig. 14 - SlicerFreeSurfer extension**

### Graphviz

[Graphviz](https://graphviz.org/download/) is a graph visualization software for representing structural information as diagrams of abstract graphs and networks.

SWANe uses Graphviz to visualize the analysis workflows as flowcharts.

This dependency is optional.

**Ubuntu –** [**Official Guide**](https://graphviz.org/download/#linux)

Open a terminal window and launch the following command:

$ sudo apt install graphviz

 ![Shape166](RackMultipart20231204-1-abwxnz_html_972592bc25f468f6.gif)

**macOS –** [**Official Guide**](https://graphviz.org/download/#mac)

We recommend you to install Graphviz using [Port](https://www.macports.org/).

Open a terminal window and launch the following command, based on the package manager you are using:

**Homebrew**

$ brew install graphviz

 ![Shape167](RackMultipart20231204-1-abwxnz_html_4d1051a4bd8619ec.gif)

**Port**

$ sudo port install graphviz

 ![Shape168](RackMultipart20231204-1-abwxnz_html_4d1051a4bd8619ec.gif)

⚠Warning

Homebrew may encounter some compatibility issues. We recommend you to use Port for Graphviz installation.

 ![Shape169](RackMultipart20231204-1-abwxnz_html_757d7077b1702853.gif)

## SWANe Installation

**Ubuntu/macOS**

On a terminal launch the following command:

$ pip3 install swane -–break-system-packages

 ![Shape170](RackMultipart20231204-1-abwxnz_html_972592bc25f468f6.gif)

ⓘInfo

Starting from Ubuntu 23.04 **apt** is the default package manager for python libraries.

SWANe is published only on **PyPi** , therefore it's necessary to allow the **pip** installation command with the argument ––break-system-packages, as shown above.

This is not necessary for previous Ubuntu versions.

 ![Shape171](RackMultipart20231204-1-abwxnz_html_fcb111497c24d190.gif)

## SWANe Executing

**Ubuntu/macOS**

On a terminal window launch the following command:

$ python3 -m swane

 ![Shape172](RackMultipart20231204-1-abwxnz_html_972592bc25f468f6.gif)

After the installation you can create a dekstop icon from the command in **Tools** menù.

![](RackMultipart20231204-1-abwxnz_html_d989a04d65a6059d.png)

**Fig. 15 - Shorcut toggle option**

## SWANe Updating

**Ubuntu/macOS**

On a terminal window launch the following command:

$ pip3 install --upgrade swane -–break-system-packages

 ![Shape173](RackMultipart20231204-1-abwxnz_html_972592bc25f468f6.gif)