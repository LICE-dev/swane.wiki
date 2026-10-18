Below some brief guides to help the User to install all the mandatory, recommended and optional dependencies of **SWANe**.

> [!IMPORTANT]
Each one of these dependencies are free and some of them are open-source.<br/>
That means that there is rarely an assistance service to resolve the issues that can occur using the software.<br/>
By the way it's always possible to find help and clarifications on the websites, official documentation and forums of the dependencies developing communities.

> [!TIP]
On Ubuntu and macOS the **[[SWANe installer|03-Getting-Started#quick-install-ubuntumacos]]** already installs Python, FSL (if you accept its license), Graphviz and all the Python packages. The guides below for these dependencies are needed only for a manual installation, while **FreeSurfer**, the **Matlab Runtime** and **3D Slicer** must always be installed separately.

> [!NOTE]
Several external tools used by **SWANe** are licensed for non-clinical, non-commercial use only. At the first launch **SWANe** asks to accept the license of each detected tool (see **[[Third-party licenses|01-The-User-Interface#third-party-licenses]]**).

***

# Python

[Python](https://www.python.org/doc/essays/blurb/) is an interpreted, object-oriented, high-level programming language with dynamic semantics.

It is the main dependency of SWANe, required from both SWANe software and most of its direct dependencies that simply can't be executed without it.

Before trying to install Python3, check your Python Version in a terminal window, launching the following command:

```
python3 --version

Python 3.12
```

If Python3 is missing or its version is \< 3.12, install Python 3.12 following the instructions below:

### Ubuntu
[**External Full Guide**](https://realpython.com/installing-python/#how-to-install-python-on-linux)

```
sudo apt update
sudo apt install python3.12 python3.12-venv python3-pip
```

> [!NOTE]
Python 3.12 is the default Python version starting from Ubuntu 24.04. On older Ubuntu versions it may be necessary to add a repository providing Python 3.12 (e.g.: the [deadsnakes PPA](https://launchpad.net/~deadsnakes/+archive/ubuntu/ppa)).

### macOS
[**External Full Guide**](https://realpython.com/installing-python/#how-to-install-python-on-macos)

Download the installer from this [link](https://www.python.org/downloads/macos/) and launch it.

> [!IMPORTANT]
On macOS with Intel CPU, use a Conda environment as described in the **[[Getting Started|03-Getting-Started#swane-on-macos-with-intel-cpu]]** section.

### Windows
[**Official Guide**](https://docs.python.org/3.12/using/windows.html)

Download the Python 3.12 installer for Windows from this [link](https://www.python.org/downloads/windows/) and launch it. Then follow the **[[Windows installation|03-Getting-Started#windows-installation]]** instructions.

***

## PIP

[PIP](https://pip.pypa.io/en/stable/) is the most common package installer for Python.

A lot of Python libraries and software, such as **SWANe**, are published on PIP.

> [!NOTE]
Usually, pip is automatically installed with Python, thus you won't need to install it manually.

After the installation of Python3, PIP can be installed following the [official guide](https://pip.pypa.io/en/stable/installation/) by launching the following command on terminal window:

### Ubuntu/macOS

```
python3 -m ensurepip --upgrade
```

***

# Python neuroimaging packages

The following mandatory dependencies are Python packages installed automatically together with **SWANe**: no manual installation is needed.

- [**dcm2niix**](https://github.com/rordenlab/dcm2niix) converts the DICOM images to the Nifti format.
- [**niimath**](https://github.com/rordenlab/niimath) performs the image maths operations.
- [**antspyx**](https://github.com/antsx/antspy) (ANTs) performs the registrations, the bias field correction and the Atropos tissue segmentation.
- [**antspynet**](https://github.com/antsx/antspynet) performs the deep-learning brain extraction.
- [**dipy**](https://dipy.org/) performs the dipy tractography engine analyses.
- [**nilearn**](https://nilearn.github.io/) performs the Python task fMRI engine analyses.

> [!NOTE]
The antspynet models, the TemplateFlow templates and the dipy HCP842 bundle atlas (about 650 MB) are downloaded at the first workflow generation that needs them.

***

# FSL

[FSL](https://fsl.fmrib.ox.ac.uk/fsl/docs/) is a comprehensive library of analysis tools for FMRI, MRI and DTI brain imaging data.

FSL is a recommended dependency of SWANe: it is required by the Resting State fMRI analysis and by the FSL processing engines (BET, FLIRT/FNIRT, XTRACT/probtrackx2, FAST, FEAT). Without FSL, SWANe uses its default processing engines. The minimum supported version is **6.0.7.8**.

> [!NOTE]
FSL is not available on Windows (see **[[SWANe on Windows|05-SWANe-on-Windows]]**).

> [!WARNING]
FSL is heavy software, the installation could take time.

> [!IMPORTANT]
FSL is free for non-commercial use only: read its [license](https://fsl.fmrib.ox.ac.uk/fsl/docs/license.html) before installing it.

### Ubuntu
[**Official Guide**](https://fsl.fmrib.ox.ac.uk/fsl/docs/install/linux.html)

Download the installer script from this [link](https://fsl.fmrib.ox.ac.uk/fsldownloads_registration), open a terminal window and launch the following command:

```
cd ~/Downloads
python3 fslinstaller.py
```

Logout and login to start using FSL.

### macOS
[**Official Guide**](https://fsl.fmrib.ox.ac.uk/fsl/docs/install/macos.html)

Download the installer script from this [link](https://fsl.fmrib.ox.ac.uk/fsldownloads_registration), open a terminal-window and launch the following command:

```
cd ~/Downloads
python3 fslinstaller.py
```

Logout and login to start using FSL.

> [!TIP]
If FSL is installed but the **SWANe** Home tab reports a locale error, see the **[[Missing locale|03-Getting-Started#missing-locale]]** troubleshot.

***

# FreeSurfer

[FreeSurfer](https://surfer.nmr.mgh.harvard.edu/fswiki/FreeSurferWiki) is a software package for the analysis and visualization of structural and functional neuroimaging data from cross-sectional or longitudinal studies.

FreeSurfer is a recommended dependency of SWANe: if it is available on your system, SWANe can run the recon-all cortical reconstruction process, the SynthSeg cortical parcellation and the segmentation of the hippocampal substructures. FreeSurfer is not available on Windows.

> [!IMPORTANT]
FreeSurfer requires a free license key: [register](https://surfer.nmr.mgh.harvard.edu/registration.html) and save the received **license.txt** file in the FreeSurfer installation folder. The **SWANe** Home tab warns if the license key is missing.

Download the right version from this [link](https://surfer.nmr.mgh.harvard.edu/fswiki/rel7downloads) and follow the configuration instructions below.

> [!NOTE]
Starting from version 8.1 FreeSurfer includes new Synth tools, that greatly improve the speed workflow execution using Deep Learning algorithms.
**SWANe** allows their use only if enough RAM is allocated to each subject (on Linux at least 14 GB for SynthSeg and SynthMorph and 20 GB for the Synth recon-all; more on macOS, where we do not recommend them).

### Ubuntu
[**Official Guide**](https://surfer.nmr.mgh.harvard.edu/fswiki/FS7_linux)

Download the .deb installer from [here](https://surfer.nmr.mgh.harvard.edu/fswiki/rel7downloads#A8.1.0_release) and launch it using:

```
# Change the name of the file if you change it during download or download another version
sudo apt install ./freesurfer_ubuntu22-8.1.0_amd64.deb
```

Remember to save the path configuration of FreeSurfer in your user terminal .profile.

> [!NOTE]
By default, the Ubuntu hidden profile file is **$HOME/.profile**. If you are using another shell, just apply these configurations in the relative profile configuration file.<br/>
Check this [guide](https://surfer.nmr.mgh.harvard.edu/fswiki/LinuxInstall) for further details.

Open it with a text editor (by default, Ubuntu uses **GNOME Text Editor**) and follow the example below, replacing the path with your current FreeSurfer installation path. By default, it should be something like **/home/freesurfer**:

```
export FREESURFER_HOME=$HOME/freesurfer
source $FREESURFER_HOME/SetUpFreeSurfer.sh
```

> [!WARNING]
FreeSurfer configuration lines should be placed **BEFORE** FSL configuration lines.

Logout and login to start using FreeSurfer.

### macOS
[**Official Guide**](https://surfer.nmr.mgh.harvard.edu/fswiki/FS7_mac)

We recommend you to install FreeSurfer using the Mac Package Installer found [here](https://surfer.nmr.mgh.harvard.edu/fswiki/rel7downloads#A8.1.0_release). Download and execute it.

Remember to save the path configuration of FreeSurfer in your user terminal profile.

> [!NOTE]
By default, the macOS hidden profile file is **$HOME/.zprofile**. If you are using another terminal, apply these configurations in the relative profile configuration file.<br/>
Check this [guide](https://surfer.nmr.mgh.harvard.edu/fswiki/MacOsInstall#SetupandConfiguration) for further details.

Open it with a text editor (by default, macOS uses  **Apple's TextEdit** ) and follow the example below, replacing the path with your current FreeSurfer installation path (**/Applications/freesurfer/{version-num}** , where {version-num} is the installed version from the official guide):

```
export FREESURFER_HOME=/Applications/freesurfer/{version-num}
source $FREESURFER_HOME/SetUpFreeSurfer.sh
```

> [!WARNING]
FreeSurfer configuration lines should be placed **BEFORE** FSL configuration lines.

## Matlab Runtime for FreeSurfer

The MATLAB Runtime is a standalone set of shared libraries that enables the execution of compiled MATLAB applications or components.

If Matlab Runtime is installed in your system, SWANe can execute [FreeSurfer](https://surfer.nmr.mgh.harvard.edu/fswiki/HippocampalSubfieldsAndNucleiOfAmygdala) to produce an automated segmentation of the hippocampal substructures and the nuclei of the amygdala.

To check if MatlabRuntime is installed or get installation instructions, enter into the **/freesurfer/bin** folder and use this command on both Ubuntu and macOS:

```
./checkMCR.sh
```

The **./CheckMCR.sh** bash file is executed by SWANe at its launch.<br />
If the SWANe terminal window returns the following alert:
```
checkMCR.sh: Permission denied
```
it means that the bash file is not executable. You can set the execution permission on the file with the following command (from the **/freesurfer/bin** folder)
```
sudo chmod + checkMCR.sh
```

> [!IMPORTANT]
If the command returns no output, MATLAB Runtime for FreeSurfer is installed, otherwise the output will suggest the command to install the dependency.<br />
For example:
```
ERROR: cannot find Matlab 2019b runtime in location:

/home/your_username/freesurfer/freesurfer/MCRv97

It is looking for either:
  bin/glnxa64/libmwlaunchermain.so (Linux 64b) or
  bin/maci64/libmwlaunchermain.dylib (Mac 64b)

The hippocampal/amygdala and brainstem modules require the (free) Matlab runtime.
You will need to download the Matlab Compiler Runtime (MCR) for Matlab 2019b.
To do so, please run the following command (you might need root permissions):

fs_install_mcr R2019b

For further details, please visit https://surfer.nmr.mgh.harvard.edu/fswiki/MatlabRuntime
```

The **fs\_install\_mcr** installation file is stored in the **/freesurfer/bin** folder and it needs the executable permission to be executed.

Set the permission with the following command:
```
sudo chmod + ./fs_install_mcr
```

Then launch the following command
```
./fs_install_mcr R2019b
```

> [!IMPORTANT]
You may need the **root** permission to execute the **fs\_install\_mcr** command.
In that case, you may need to insert into the installing command the **$FREESURFER_HOME** local variable.
Be sure to follow the instructions that will appear on your terminal window. 

## FreeSurfer/FSL conflict with Python

A [known issue](https://github.com/freesurfer/freesurfer/pull/1072) with FSL \>= 6.0.6 can cause the error shown in the following screenshot.

![FSL/FreeSurfer Conflict](https://github.com/LICE-dev/swane/assets/65612564/cb6abcc9-d4c6-479b-bfa6-6d7c6db1ce66)

To fix it, you can follow the instruction displayed in the alert window.

We recommend you to use the automatic error fixing option.

***

# 3D Slicer

[3D Slicer](https://www.slicer.org/) is a software for visualization, processing, segmentation, registration and analysis of medical, biomedical and other 3D images and meshes and for planning and navigating image-guided processes.

3D Slicer is a recommended dependency of SWANe: if it is available, SWANe will export workflow outputs in a complete and ready-to-use multimodal scene and will generate 3D models for better visualization of analysis results. 3D Slicer is also required by the Venous CT analysis.

SWANe searches for the 3D Slicer installation automatically. If 3D Slicer is installed in a non-standard location, set its executable in the **3D Slicer path** option of the **[[Application Settings|01-The-User-Interface#global-settings]]**.

Download the right version from this [link](https://download.slicer.org/), then follow the configuration instructions below.

### Ubuntu
[**Official Guide**](https://slicer.readthedocs.io/en/latest/user_guide/getting_started.html#linux)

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

**SWANe** will try to install the required extensions automatically.
If the automatic installation fails, please install the following extensions:
- **SlicerFreeSurfer**
- **SurfaceWrapSolidify**

### macOS
[**Official Guide**](https://slicer.readthedocs.io/en/latest/user_guide/getting_started.html#mac)

[Download](https://download.slicer.org/) and open the macOS release.

Drag the Slicer application (Slicer.app) to a location of your choice (usually the Applications folder).

If the automatic installation fails, please install the **SlicerFreeSurfer** and **SurfaceWrapSolidify** extensions with the 3D Slicer Extensions Manager.

### Windows
[**Official Guide**](https://slicer.readthedocs.io/en/latest/user_guide/getting_started.html#windows)

[Download](https://download.slicer.org/) and launch the Windows installer.

> [!NOTE]
On Windows the 3D Slicer integration is best-effort. If **SWANe** does not find 3D Slicer, set the path of `Slicer.exe` in the **3D Slicer path** option of the **[[Application Settings|01-The-User-Interface#global-settings]]**.

***

# Graphviz

[Graphviz](https://graphviz.org/download/) is a graph visualization software for representing structural information as diagrams of abstract graphs and networks.

**SWANe** uses Graphviz to visualize the analysis workflows as flowcharts.

This dependency is optional: without it, the workflow charts are not displayed in the **Workflow execution** subtab.

### Ubuntu
[**Official Guide**](https://graphviz.org/download/#linux)

Open a terminal window and launch the following command:

```
sudo apt install graphviz
```

### macOS
[**Official Guide**](https://graphviz.org/download/#mac)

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
Homebrew may encounter some compatibility issues. We recommend you to use [Port](https://www.macports.org/) for Graphviz installation.

### Windows
[**Official Guide**](https://graphviz.org/download/#windows)

Download and launch the Windows installer, and choose to add Graphviz to the system `PATH` during the installation. Alternatively, from a PowerShell window:

```
winget install graphviz
```