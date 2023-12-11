> [!TIP]
Some of **SWANe** analyses can be expensive in terms of resources, expecially with high resolution series.<br/>
We suggest to use a PC with at least a 4-Core CPU and 8 GB RAM.

## Suggested OS Versions

### Ubuntu

**SWANe** is developed and optimized for **Ubuntu \> 20.XX**.

Other Linux Distros with the required dependencies can run SWANe, but this guide will only cover the Distros specified above.

### macOS

**SWANe** is developed and optimized for **macOS \> 12.5.XX**.

> [!TIP]
Installing some of these dependencies can be tricky. If you are unfamiliar with Mac or Linux operating systems we recommend you to read the Dependency Installation Guides section for a complete installation guide.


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

**SWANe** uses the following Python Packages:

- Networkx \< 3.0
- Nipype
- Pyside6
- Pydicom
- Configparser
- Psutil
- Pyshortcuts
- Matplotlib
- Nibabel

> [!NOTE]
In case your environment lacks some of the above packages in the required version, SWANe will install them for you during its installation run.


## Package/Software Installation Order

Below the recommend software/package installation order to make sure SWANe works properly:

- Python
- Pip
- Dcm2niix
- FSL
- FreeSurfer
- Matlab Runtime
- 3D Slicer
- Graphviz
- SWANe


## Dependencies Installation Guides

Below some brief guides to help the User to install all the mandatory and optional dependencies of SWANe.

> [!IMPORTANT]
Each one of these dependencies are free and some of them are open-source.<br/>
That means that there is rarely an assistance service to resolve the issues that can occur using the softwares.<br/>
By the way it's always possible to find help and clarifications on the websites, official documentations and forums of the dependencies developing communities.


### Python

[Python](https://www.python.org/doc/essays/blurb/) is an interpreted, object-oriented, high-level programming language with dynamic semantics.

It is the main dependency of SWANe, required from both SWANe software and most of its direct dependencies that simply can't be executed without it.

Before trying to install Python3, check your Python Version on a terminal window, launching the following command:

```
python3 --version

Python 3.9.6
```

If Python3 is missing or its version is \< 3.7, install Python 3.10 following the instructions below:

**Ubuntu –** [**External Full Guide**](https://realpython.com/installing-python/#how-to-install-python-on-linux)

```
sudo apt update
sudo apt install python3.10 python3-pip

Python 3.9.6
```

**macOS –** [**External Full Guide**](https://realpython.com/installing-python/#how-to-install-python-on-macos)

Download the installer from this [link](https://www.python.org/downloads/macos/) and launch it.

### PIP

[PIP](https://pip.pypa.io/en/stable/) is the most common package installer for Python.

A lot of Python libraries and softwares, such as SWANe, are published on PIP.

After the installation of Python3, PIP can be installed following the [official guide](https://pip.pypa.io/en/stable/installation/) by launching the following command on terminal window:

```
python3 -m ensurepip --upgrade
```

### Dmc2niix

[Dcm2niix](https://github.com/rordenlab/dcm2niix)[2] is designed to convert neuroimaging data from the DICOM format to the Nifti format.

Many scientific tools expect medical images to be stored in the Nifti format, much simplier than the DICOM format. That's why dcm2niix is one of the mandatory dependencies of SWANe.

**Ubuntu –** [**Official Guide**](/Users/annaelisabettavaudano/Downloads/Ubuntu)

On a terminal window launch the following command:

```
sudo apt install dcm2niix
```

**macOS –** [**Official Guide**](https://github.com/rordenlab/dcm2niix#:~:text=cmake%20pkg%2Dconfig-,MacOS,-%3A%20brew%20install)

On a terminal window launch the following command:

```
sudo port install dcm2niix
```

> [!NOTE]
The command above is using MacPorts (port command).<br />
You can use another macOS package manager, but for this dependency we suggest you to use MacPorts.

> [!TIP]
If you have difficulty installing dcm2niix via MacPorts, you can download and execute the latest Mac Package Installer (.pkg file) from the official [GitHub Releases](https://github.com/rordenlab/dcm2niix/releases) webpage.

### FSL

[FSL](https://fsl.fmrib.ox.ac.uk/fsl/fslwiki/FSL)[4] is a comprehensive library of analysis tools for FMRI, MRI and DTI brain imaging data.

It's one of the mandatory dependencies of SWANe.

> [!WARNING]
FSL is a heavy software, the installation could take time.<br/>
Some of the oldest 6.0.5.X versions encounter issues with the Robust parameter. To avoid them, please install the recommended FSL version (6.0.6).

**Ubuntu –** [**Official Guide**](https://fsl.fmrib.ox.ac.uk/fsl/fslwiki/FslInstallation#Installing_FSL)

Download the installer script from this [link](http://fsl.fmrib.ox.ac.uk/fsldownloads), open a terminal window and launch the following command:

```
cd ~/Downloads
python3 fslinstaller.py
```

Logout and login to start using FSL.

**macOS –** [**Official Guide**](https://fsl.fmrib.ox.ac.uk/fsl/fslwiki/FslInstallation#Installing_FSL)

Download the installer script from this [link](http://fsl.fmrib.ox.ac.uk/fsldownloads), open a terminal-window and launch the following command:

```
cd ~/Downloads
python3 fslinstaller.py
```

Logout and login to start using FSL.

### FreeSurfer

[FreeSurfer](https://surfer.nmr.mgh.harvard.edu/fswiki/FreeSurferWiki)[3] is a software package for the analysis and visualization of structural and functional neuroimaging data from cross-sectional or longitudinal studies.

If FreeSurfer is available on your system, SWANe can run recon-all cortical reconstruction process.

Download the right version from this [link](https://surfer.nmr.mgh.harvard.edu/fswiki/rel7downloads) and follow the configuration instructions below.

**Ubuntu –** [**Official Guide**](https://surfer.nmr.mgh.harvard.edu/fswiki/FS7_linux#InstallationwiththeTarArchive)

We recommend you to install FreeSurfer using the Tar Archive. Download Ubuntu tar archive from [here](https://surfer.nmr.mgh.harvard.edu/fswiki/rel7downloads), copy it in your home folder and extract it with the following commands (change the file name with your actual downloaded file):

```
cd $HOME
tar -v -zxpf freesurfer-linux-ubuntu22\_amd64-7.3.2.tar.gz
```

Remember to save the path configuration of FreeSurfer in your user terminal .profile.

> [!NOTE]
By default, the Ubuntu hidden profile file is **$HOME/.profile**. If you are using another shell, just apply these configurations in the relative profile configuration file.<br/>
Check this [guide](https://surfer.nmr.mgh.harvard.edu/fswiki/LinuxInstall) for further details.


Open it with a text editor (by default, macOS uses **GNOME Text Editor**) and follow the example below, replacing the path with your current FreeSurfer local path. By default it should be something like **/home/freesurfer**, which should contain a **SetUpFreeSurfer.sh** file:

> **$HOME/.profile**
> export FREESURFER\_HOME=$HOME/freesurfer
> source $FREESURFER\_HOME/SetUpFreeSurfer.sh

> [!WARNING]
FreeSurfer configuration lines should be placed **BEFORE** FSL configuration lines.

Logout and login to start using FreeSurfer.

**macOS –** [**Official Guide**](https://surfer.nmr.mgh.harvard.edu/fswiki/FS7_mac#UsingtheMacPackageInstaller)

We recommend you to install FreeSurfer using the Mac Package Installer found [here](https://surfer.nmr.mgh.harvard.edu/fswiki/rel7downloads). Just download and execute it.

Remember to save the path configuration of FreeSurfer in your user terminal profile.

> [!NOTE]
By default, the macOS hidden profile file is **$HOME/.zprofile**. If you are using another terminal, apply these configurations in the relative profile configuration file.<br/>
Check this [guide](https://surfer.nmr.mgh.harvard.edu/fswiki/MacOsInstall#SetupandConfiguration) for further details.

Open it with a text editor (by default, macOS uses  **Apple's TextEdit** ) and follow the example below, replacing the path with your current FreeSurfer local path (**/Applications/freesurfer/{version-num}** , where {version-num} is the installed version from the official guide, containing the **SetUpFreeSurfer.sh** file):

> **$HOME/.<profile**
> export FREESURFER\_HOME=/Applications/freesurfer/{version-num}
> source $FREESURFER\_HOME/SetUpFreeSurfer.sh

> [!WARNING]
FreeSurfer configuration lines should be placed **BEFORE** FSL configuration lines.

### Matlab Runtime for FreeSurfer

The MATLAB Runtime is a standalone set of shared libraries that enables the execution of compiled MATLAB applications or components.

If Matlab Runtime is installed in your system, SWANe can execute [FreeSurfer](https://surfer.nmr.mgh.harvard.edu/fswiki/HippocampalSubfieldsAndNucleiOfAmygdala) to produce an automated segmentation of the hippocampal substructures and the nuclei of the amygdala.

To check if MatlabRuntime is installed or get installation instructions, use this command on both Ubuntu and macOS:

$ checkMCR.sh

The Matlab Runtime installer can be downloaded on the [official website](https://it.mathworks.com/products/compiler/matlab-runtime.html) of Mathworks.

We recommend you to download the R2019b version and install it.

Example of installation command:

```
fs\_install\_mcr R2019b
```

### 3D Slicer

[3D Slicer](https://www.slicer.org/)[1] is a software for visualization, processing, segmentation, registration and analysis of medical, biomedical and other 3D images and meshes and for planning and navigating image-guided processes.

If Slicer is available, SWANe will export workflow outputs in a complete and ready-to-use multimodal scene and will generate 3D models to better visualization of analysis results.

Download the right version from this [link](https://download.slicer.org/), then follow the configuration instructions below.

**Ubuntu –** [**Official Guide**](https://slicer.readthedocs.io/en/latest/user_guide/getting_started.html#linux)

[Download](https://download.slicer.org/) and extract the Linux release (.tar.gz file). Execute Slicer from the application folder.

```
cd $HOME
tar -v -zxpf Slicer-5.2.2-linux-amd64.tar.gz
```

It may be necessary to install some additional packages depending on the Ubuntu version, launching these commands in a terminal window.

```
sudo apt install libpulse-dev libnss3 libglu1-mesa
sudo apt install --reinstall libxcb-xinerama0
```

Install the **SlicerFreeSurfer** Extension.

> [!WARNING]
In some versions of 3D Slicer the Extension Manager seems to be bugged and does not allow searching for additional extensions. If you encounter a similar problem, just download the SlicerFreeSurfer Extension from the [Slicer Extensions Manager](https://extensions.slicer.org/view/SlicerFreeSurfer/31317/linux) and import it to your local 3D Slicer Extensions Manager.

**macOS –** [**Official Guide**](https://slicer.readthedocs.io/en/latest/user_guide/getting_started.html#mac)

[Download](https://download.slicer.org/) and open the macOS release.

Drag the Slicer application (Slicer.app) to a location of your choice (usually the Applications folder).

Install the **SlicerFreeSurfer** Extension.

### Graphviz

[Graphviz](https://graphviz.org/download/) is a graph visualization software for representing structural information as diagrams of abstract graphs and networks.

**SWANe** uses Graphviz to visualize the analysis workflows as flowcharts.

This dependency is optional.

**Ubuntu –** [**Official Guide**](https://graphviz.org/download/#linux)

Open a terminal window and launch the following command:

```
sudo apt install graphviz
```

**macOS –** [**Official Guide**](https://graphviz.org/download/#mac)

We recommend you to install Graphviz using [Port](https://www.macports.org/).

Open a terminal window and launch the following command, based on the package manager you are using:

**Homebrew**
```
brew install graphviz
```

**Port**
```
sudo port install graphviz
```

> [!TIP]
Homebrew may encounter some compatibility issues. We recommend you to use Port for Graphviz installation.


## SWANe Installation

**Ubuntu/macOS**

On a terminal launch the following command:

```
pip3 install swane -–break-system-packages
```

> [!IMPORTANT]
Starting from Ubuntu 23.04 **apt** is the default package manager for python libraries.<br/>
**SWANe** is published only on **PyPi**, therefore it's necessary to allow the **pip** installation command with the argument **––break-system-packages**, as shown above.<br/>
This is not necessary for previous Ubuntu versions.

## SWANe Executing

**Ubuntu/macOS**

On a terminal window launch the following command:

```
python3 -m swane
```

After the installation you can create a dekstop icon from the command in **Tools** menù.

## SWANe Updating

**Ubuntu/macOS**

On a terminal window launch the following command:

```
pip3 install --upgrade swane -–break-system-packages
```

## Troubleshots

### SWANe and Anaconda

**Anaconda** is a distribution of the Python and R programming languages for scientific computing.

Anaconda uses its own environment and its own python interpreter for the execution of packages and softwares, and it is often set as the default environment in the terminal window of the OS after its installation.

Currently there is no **SWANe** version compatible with the Anaconda environment due a known issue with FSL and some of its functions (e.g.: the BET function).

We're working on it, but in the meantime, to make sure **SWANe** can work properly, you can launch the SWANe installation command outside the Anaconda environment to execute it without using the Anaconda python interpreter.

To point the right python interpreter you can specify its full path in the installation and launch command of **SWANe**.

After the installation you can also create a customized alias to make it easier to start **SWANe**.

### Missing liblxml2

**libxml2** is a C library and a direct and mandatory dependency for a wide range of other libraries.

If the installation of SWANe fails because this library is not present in your OS, you can easily solve the issue by installing the [**lxml toolkit**](https://lxml.de/installation.html).

**Ubuntu**

On a terminal window launch the following command:

```
sudo apt-get install python3-lxml
```

**macOS**

On a terminal window launch the following command:

```
sudo port install py27-lxml
```

If you haven't already done it, your OS will ask you to install **Xcode**.