> [!TIP]
Some of **SWANe** analyses can be expensive in terms of resources, especially with high-resolution series.<br/>
We suggest using a PC with at least a 4-Core CPU and 8 GB RAM.

# Suggested OS Versions

### Ubuntu

**SWANe** is developed and optimized for **Ubuntu \> 20.XX**.

Other Linux Distros with the required dependencies can run SWANe, but this guide will only cover the Distros specified above.

### macOS

**SWANe** is developed and optimized for **macOS \> 12.5.XX**.

> [!TIP]
Installing some of these dependencies can be tricky. If you are unfamiliar with Mac or Linux operating systems we recommend you to read the Dependency Installation Guides section for a complete installation guide.

***

# Mandatory Dependencies

| **Software** | **Minimum Version** | **Official Installation Guide** |
| --- | --- | --- |
| [python](https://www.python.org/) | [3.10](https://www.python.org/downloads/) |   |
| [dcm2niix](https://github.com/rordenlab/dcm2niix) | [1.0.20220720](https://github.com/rordenlab/dcm2niix/tree/v1.0.20220720) | [Link](https://github.com/rordenlab/dcm2niix#install) |
| [fsl](https://fsl.fmrib.ox.ac.uk/fsl/fslwiki/) | [6.0.6](https://fsl.fmrib.ox.ac.uk/fsl/fslwiki/FslInstallation) | [Link](https://fsl.fmrib.ox.ac.uk/fsl/fslwiki/FslInstallation#Installing_FSL) |

***

# Optional Dependencies

| **Software** | **Minimum Version** | **Official Installation Guide** |
| --- | --- | --- |
| [FreeSurfer](https://surfer.nmr.mgh.harvard.edu/) | [7.3.2](https://github.com/freesurfer/freesurfer/tree/v7.3.2) | [Linux](https://surfer.nmr.mgh.harvard.edu/fswiki/FS7_linux) - [macOS](https://surfer.nmr.mgh.harvard.edu/fswiki/FS7_mac) |
| [3D Slicer](https://www.slicer.org/) | [5.2.1](https://www.slicer.org/wiki/Documentation/Nightly/FAQ/General#Where_can_I_download_Slicer.3F) | [Linux](https://slicer.readthedocs.io/en/latest/user_guide/getting_started.html#linux) - [macOS](https://slicer.readthedocs.io/en/latest/user_guide/getting_started.html#mac) |
| [graphviz](https://graphviz.org/) | [0.2.2](https://github.com/graphp/graphviz/tree/v0.2.2) | [Linux](https://graphviz.org/download/#linux) - [macOS](https://graphviz.org/download/#mac) |

***

# Python Packages

**SWANe** uses the following Python Packages:

- networkx (\<3.0)
- nipype (1.8.6)
- PySide6 (6.4.3)
- PySide6_VerticalQTabWidget (0.0.3)
- pydicom (2.3.1)
- configparser (5.3.0)
- psutil (5.9.4)
- swane_supplement (>=0.1.2)
- matplotlib (3.5.2)
- nibabel (5.0.0)
- packaging
- GPUtil (1.4.0)
- numpy

> [!NOTE]
In case your environment lacks some of the above packages in the required version, **SWANe** installation process will retrieve them.

> [!NOTE]
**swane_supplement** is a **SWANe** companion package for the assets management (ie: templates, images, protocols files).

## Package/Software Installation Order

Below the recommend software/package installation order to make sure SWANe works properly:

- Python
- Pip
- Dcm2niix
- FSL
- FreeSurfer
- Matlab Runtime for FreeSurfer
- 3D Slicer
- Graphviz
- SWANe

***

# SWANe Installation

There are two main ways to install SWANe on your machine:
- The first one is to use PIP, a package installer for Python on which SWANe has been published.
- The second one is to launch the following bash script LINK written by the SWANe developers.

## Bash Script Installation
The bash script is suggested for the users with fewer computer skills.<br/>
The script checks the .profile configuration to avoid the use of a wrong version on python3 for the installation of the software and creates a virtual environment dedicated to SWANe, in which it will be installed along with all its direct dependencies.

> [!WARNING]
The user will still have to manually install all the third part softwares needed for the correct functioning of SWANe (for example: FSL).

## PIP Installation
The installation via PIP will install SWANe on the environment and with the python version chosen by the user.

> [!WARNING]
Please pay attention to well known [installationissues](https://github.com/LICE-dev/swane/wiki/03-Getting-Started#swane-and-conda) listed below on this guide.

### Ubuntu/macOS

On a terminal launch the following command:

```
pip3 install swane --break-system-packages
```

> [!IMPORTANT]
Starting from Ubuntu 23.04 **apt** is the default package manager for python libraries.<br/>
**SWANe** is published only on **PyPi**, therefore it's necessary to allow the **pip** installation command with the argument **––break-system-packages**, as shown above.<br/>
This is not necessary for previous Ubuntu versions.

## Scipy error with Apple Silicon mac

During **SWANe** installation with pip, the following error may occur on hardware with Apple Silicon CPU:

```
pip3 install swane
[…]
error: metadata-generation-failed
```

To fix it, you can install Scipy manually with Homebrew before SWANe, using the following command:

```
brew install scipy
```

***

# SWANe Executing

### Ubuntu/macOS

On a terminal window launch the following command:

```
python3 -m swane
```

## Ubuntu Freesurfer and tcsh

After the installation of FreeSurfer, the following error may occur at SWANe launching:

$ /usr/local/freesurfer/bin/recon-all: /bin/tcsh: badinterpreter: No such file or directory

To solve it, launch the following installation command.

```
sudo apt install tcsh
```

***

# SWANe Updating

### Ubuntu/macOS

On a terminal window launch the following command:

```
pip3 install --upgrade swane --break-system-packages
```

***

# Troubleshots

## SWANe and Conda

**Conda** is a a package and environment management system, widely used for Python and R.

Conda uses its own environment and its own python interpreter for the execution of packages and software, and it is often set as the default environment in the terminal window of the OS after its installation.

Currently, there is no **SWANe** version compatible with the Conda environment due to a known issue with FSL and some of its functions (e.g.: the BET function).

We're working on it, but in the meantime, to make sure **SWANe** can work properly, you can launch the SWANe installation command outside the Conda environment to execute it without using the Conda python interpreter.

To point the right Python interpreter, you can specify its full path in the installation and launch command of **SWANe**.

After the installation, you can also create a customized alias to make it easier to start **SWANe**.

## Missing liblxml2

**libxml2** is a C library and a direct and mandatory dependency for a wide range of other libraries.

If the installation of SWANe fails because this library is not present in your OS, you can easily solve the issue by installing the [**lxml toolkit**](https://lxml.de/installation.html).

### Ubuntu

On a terminal window launch the following command:

```
sudo apt install python3-lxml
```

### macOS

On a terminal window launch the following command:

```
sudo port install py27-lxml
```

If you haven't already done it, your OS will ask you to install **Xcode**.