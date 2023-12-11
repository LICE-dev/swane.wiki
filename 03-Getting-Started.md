> [!TIP]
Some of **SWANe** analyses can be expensive in terms of resources, expecially with high resolution series.<br/>
We suggest to use a PC with at least a 4-Core CPU and 8 GB RAM.

# Suggested OS Versions

## Ubuntu

**SWANe** is developed and optimized for **Ubuntu \> 20.XX**.

Other Linux Distros with the required dependencies can run SWANe, but this guide will only cover the Distros specified above.

## macOS

**SWANe** is developed and optimized for **macOS \> 12.5.XX**.

> [!TIP]
Installing some of these dependencies can be tricky. If you are unfamiliar with Mac or Linux operating systems we recommend you to read the Dependency Installation Guides section for a complete installation guide.

***

# Mandatory Dependencies

| **Software** | **Minimum Version** | **Recommended Version** | **Official Installation Guide** |
| --- | --- | --- | --- |
| [python](https://www.python.org/) | [3.7](https://www.python.org/downloads/) | [3.10](https://www.python.org/downloads/) |   |
| [dcm2niix](https://github.com/rordenlab/dcm2niix) | [1.0.202111006](https://github.com/rordenlab/dcm2niix/tree/v1.0.20211006) | [1.0.20220720](https://github.com/rordenlab/dcm2niix/tree/v1.0.20220720) | [Link](https://github.com/rordenlab/dcm2niix#install) |
| [fsl](https://fsl.fmrib.ox.ac.uk/fsl/fslwiki/) | [6.0.0](https://fsl.fmrib.ox.ac.uk/fsl/fslwiki/FslInstallation) | [6.0.6](https://fsl.fmrib.ox.ac.uk/fsl/fslwiki/FslInstallation) | [Link](https://fsl.fmrib.ox.ac.uk/fsl/fslwiki/FslInstallation#Installing_FSL) |

***

# Optional Dependencies

| **Software** | **Minimum Version** | **Recommended Version** | **Official Installation Guide** |
| --- | --- | --- | --- |
| [FreeSurfer](https://surfer.nmr.mgh.harvard.edu/) | [7.0.0](https://github.com/freesurfer/freesurfer/tree/v7.0.0) | [7.3.2](https://github.com/freesurfer/freesurfer/tree/v7.3.2) | [Linux](https://surfer.nmr.mgh.harvard.edu/fswiki/FS7_linux) - [macOS](https://surfer.nmr.mgh.harvard.edu/fswiki/FS7_mac) |
| [3D Slicer](https://www.slicer.org/) | [5.0.0](https://www.slicer.org/wiki/Documentation/Nightly/FAQ/General#Where_can_I_download_Slicer.3F) | [5.2.1](https://www.slicer.org/wiki/Documentation/Nightly/FAQ/General#Where_can_I_download_Slicer.3F) | [Linux](https://slicer.readthedocs.io/en/latest/user_guide/getting_started.html#linux) - [macOS](https://slicer.readthedocs.io/en/latest/user_guide/getting_started.html#mac) |
| [graphviz](https://graphviz.org/) | [0.2.0](https://github.com/graphp/graphviz/tree/v0.2.0) | [0.2.2](https://github.com/graphp/graphviz/tree/v0.2.2) | [Linux](https://graphviz.org/download/#linux) - [macOS](https://graphviz.org/download/#mac) |

***

# Python Packages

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

***

# SWANe Installation

**Ubuntu/macOS**

On a terminal launch the following command:

```
pip3 install swane -–break-system-packages
```

> [!IMPORTANT]
Starting from Ubuntu 23.04 **apt** is the default package manager for python libraries.<br/>
**SWANe** is published only on **PyPi**, therefore it's necessary to allow the **pip** installation command with the argument **––break-system-packages**, as shown above.<br/>
This is not necessary for previous Ubuntu versions.

## Scipy error with Apple Silicon mac

During SWANe installation with pip, the following error may occur on hardwares with Apple Silicon CPU:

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

**Ubuntu/macOS**

On a terminal window launch the following command:

```
python3 -m swane
```

## Ubuntu Freesurfer and tcsh

After the installation of FreeSurfer, the following error may occour at SWANe launching:

$ /usr/local/freesurfer/bin/recon-all: /bin/tcsh: badinterpreter: No such file or directory

To solve it, launch the following install command.

```
sudo apt install tcsh
```

***

# SWANe Updating

**Ubuntu/macOS**

On a terminal window launch the following command:

```
pip3 install --upgrade swane -–break-system-packages
```

***

# Troubleshots

## SWANe and Anaconda

**Anaconda** is a distribution of the Python and R programming languages for scientific computing.

Anaconda uses its own environment and its own python interpreter for the execution of packages and softwares, and it is often set as the default environment in the terminal window of the OS after its installation.

Currently there is no **SWANe** version compatible with the Anaconda environment due a known issue with FSL and some of its functions (e.g.: the BET function).

We're working on it, but in the meantime, to make sure **SWANe** can work properly, you can launch the SWANe installation command outside the Anaconda environment to execute it without using the Anaconda python interpreter.

To point the right python interpreter you can specify its full path in the installation and launch command of **SWANe**.

After the installation you can also create a customized alias to make it easier to start **SWANe**.

## Missing liblxml2

**libxml2** is a C library and a direct and mandatory dependency for a wide range of other libraries.

If the installation of SWANe fails because this library is not present in your OS, you can easily solve the issue by installing the [**lxml toolkit**](https://lxml.de/installation.html).

### **Ubuntu**

On a terminal window launch the following command:

```
sudo apt-get install python3-lxml
```

### **macOS**

On a terminal window launch the following command:

```
sudo port install py27-lxml
```

If you haven't already done it, your OS will ask you to install **Xcode**.