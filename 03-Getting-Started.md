> [!TIP]
Some of **SWANe** analyses can be expensive in terms of resources, especially with high-resolution series.<br/>
We suggest using a PC with at least a 4-Core CPU and 8 GB RAM. Some processing engines need more RAM per subject (e.g.: 5 GB for the antspynet brain extraction, 6 GB for the dipy tractography and the Python task fMRI engines, 14 GB or more for the FreeSurfer Synth tools).

# Suggested OS Versions

### Ubuntu

**SWANe** is developed and optimized for **Ubuntu \> 20.XX**.

Other Linux Distros with the required dependencies can run SWANe, but this guide will only cover the Distros specified above.

### macOS

**SWANe** is developed and optimized for **macOS \> 12.5.XX**, on both Apple Silicon and Intel CPUs.

> [!IMPORTANT]
On **macOS with Intel CPU**, TensorFlow (required by antspynet) is not available on PyPI: use the [installer](#quick-install-ubuntumacos), which installs it from conda-forge, or follow the [manual instructions](#swane-on-macos-with-intel-cpu).

### Windows

**SWANe** can run natively on **Windows 10/11** with **experimental** support: FSL and FreeSurfer are not available on Windows, so only the analyses and the processing engines that do not need them can be used, and the 3D Slicer integration is best-effort. To use all the **SWANe** analyses on Windows, run it in the Windows Subsystem for Linux (WSL). See the **[[SWANe on Windows|05-SWANe-on-Windows]]** section.

> [!TIP]
Installing some of these dependencies can be tricky. If you are unfamiliar with them, we recommend you to read the **[[Dependencies Guides|04-Dependencies-Guides]]** section for a complete installation guide.

***

# Mandatory Dependencies

| **Software** | **Minimum Version** | **Official Installation Guide** |
| --- | --- | --- |
| [python](https://www.python.org/) | [3.12](https://www.python.org/downloads/) |   |

The other mandatory dependencies shown in the **SWANe** Home tab (**dcm2niix**, **antspyx**, **antspynet**, **dipy** and **nilearn**) are Python packages installed automatically together with **SWANe**. With them, **SWANe** can run all the analyses with the default processing engines, except the Resting State fMRI and the FreeSurfer analysis.

***

# Recommended Dependencies

| **Software** | **Minimum Version** | **Official Installation Guide** | **Note** |
| --- | --- | --- | --- |
| [fsl](https://fsl.fmrib.ox.ac.uk/fsl/docs/) | [6.0.7.8](https://fsl.fmrib.ox.ac.uk/fsl/docs/install/index.html) | [Link](https://fsl.fmrib.ox.ac.uk/fsl/docs/install/index.html) | Required by the Resting State fMRI analysis and the FSL processing engines. Not available on Windows |
| [FreeSurfer](https://surfer.nmr.mgh.harvard.edu/) | [7.3.2](https://github.com/freesurfer/freesurfer/tree/v7.3.2) | [Linux](https://surfer.nmr.mgh.harvard.edu/fswiki/FS7_linux) - [macOS](https://surfer.nmr.mgh.harvard.edu/fswiki/FS7_mac) | Use 8.1.0 for Synth tools. Not available on Windows |
| [3D Slicer](https://www.slicer.org/) | [5.2.1](https://www.slicer.org/wiki/Documentation/Nightly/FAQ/General#Where_can_I_download_Slicer.3F) | [Linux](https://slicer.readthedocs.io/en/latest/user_guide/getting_started.html#linux) - [macOS](https://slicer.readthedocs.io/en/latest/user_guide/getting_started.html#mac) - [Windows](https://slicer.readthedocs.io/en/latest/user_guide/getting_started.html#windows) | Best-effort on Windows |

The [installer](#quick-install-ubuntumacos) installs Python 3.12 and, if you accept its license, a minimal FSL.

# Optional Dependencies

| **Software** | **Minimum Version** | **Official Installation Guide** | **Note** |
| --- | --- | --- | --- |
| [graphviz](https://graphviz.org/) | [0.2.2](https://github.com/graphp/graphviz/tree/v0.2.2) | [Linux](https://graphviz.org/download/#linux) - [macOS](https://graphviz.org/download/#mac) - [Windows](https://graphviz.org/download/#windows) | Used only to draw the workflow charts |

***

# Python Packages

**SWANe** uses the following Python Packages:
- networkx == 3.4.2
- nipype == 1.12.0
- PySide6
- pydicom == 3.0.2
- psutil == 7.0.0
- matplotlib \>= 3.10.1,\<3.11
- nibabel \>= 5.3.0,\<6
- nitransforms \>= 25.1.0
- dcm2niix \>= 1.0.20241211,\<= 1.0.20260724
- niimath == 1.0.20260924
- packaging
- PySide6_VerticalQTabWidget == 0.0.3
- dipy == 1.12.1
- dicom-sequence-classifier == 1.0.5
- ica_aroma_py == 0.1.4
- nilearn == 0.10.4
- scikit-learn \>= 1.5.0
- antspyx \>= 0.6.2 (0.6.1 on macOS with Intel CPU)
- antspynet \>= 0.3.2
- tensorflow \>= 2.20.0 (to be installed with Conda on macOS with Intel CPU)
- certifi
- numpy \>= 2.2.0
- cryptography
- threadpoolctl == 3.6.0
- filelock \>= 3.20.3,\<4
- templateflow \>= 24.0.0
- vtk

> [!NOTE]
In case your environment lacks some of the above packages in the required version, **SWANe** installation process will retrieve them.

> [!NOTE]
The templates, the antspynet models and the dipy bundle atlas are not included in the installation: **SWANe** downloads them at the first workflow generation, so an internet connection is required at that time.

***

# SWANe Installation

On Ubuntu and macOS the recommended installation method is the **SWANe installer**, which builds a complete and isolated **SWANe** environment with a single command. The [manual installation](#manual-installation) with pip remains available as an alternative.

> [!NOTE]
The installer does not install **FreeSurfer**, the **Matlab Runtime for FreeSurfer** and **3D Slicer**: install them separately following the **[[Dependencies Guides|04-Dependencies-Guides]]**, before or after **SWANe**.

## Quick install (Ubuntu/macOS)

On a terminal launch the following command:

```
curl -fsSL https://raw.githubusercontent.com/LICE-dev/swane/main/installer/install_swane.sh | bash
```

At the end, open a new terminal and launch **SWANe** with the `swane` command (see **[[SWANe Executing|03-Getting-Started#swane-executing]]**).

> [!IMPORTANT]
FSL is free for non-commercial use only, under its own [license](https://fsl.fmrib.ox.ac.uk/fsl/docs/license.html): installing it means accepting that license. Before installing FSL, the installer links its license and installs FSL only if you type `yes`.

> [!NOTE]
Run the installer from a terminal where no conda environment whose name starts with `swane` (e.g.: `swane-env`) is active: otherwise it stops before changing anything and asks you to run `conda deactivate` (or to open a new terminal). On a Mac, do not run it from a terminal running under Rosetta.

### What the installer asks

Every prompt is read from the terminal, so the installer also works through `curl | bash`. Before changing anything it asks two questions:

1. **Which conda to use**: it lists every conda it finds (FSL excluded) plus *Download and install a new Miniforge*. Type `yes` for the first one or the number of another; for a new Miniforge it then asks where to install it.
2. **Where to put the SWANe environments**: it proposes the environments folder of the chosen conda; type `yes` or another folder. Only that folder is searched for `swane-env` and `swane-fsl`: environments with the same names elsewhere (e.g.: in another conda) are never used or changed.

A rerun proposes the choices of the previous run (the ones the `swane` launcher points to); choosing another folder creates new environments there and leaves the old ones untouched. The options `--yes`, `--conda-root`, `--miniforge-prefix` and `--install-dir` answer the questions without asking.

### What the installer does

- **conda**: the conda you choose among the ones the installer finds or a new [Miniforge](https://conda-forge.org/download/) (proposed in `~/miniforge3`, a fixed, checksum-verified release). It never runs `conda init`, does not change `~/.condarc` and never uses the conda `defaults` channel.
- **swane-env**: creates a Python 3.12 conda environment named `swane-env` (in the environments folder of conda, or in the folder given with `--install-dir`) with **SWANe** and all its Python dependencies (dcm2niix included), Graphviz if it is not already available and, on Intel Macs, TensorFlow from conda-forge.
- **swane-fsl** (optional): installs a minimal FSL (the oldest release supported by **SWANe**, currently 6.0.7.8) in its own conda environment, and makes it available to **SWANe** only while `swane-env` is active. An FSL already installed on your computer is reused if it is recent enough. Without FSL (`--no-fsl`, or if you do not accept its license) **SWANe** works with its default processing engines, but the Resting State fMRI analysis and the FSL engines are not available.
- **Ubuntu system packages**: on Linux with `apt`, it asks once for `sudo` to install the system packages needed by 3D Slicer, `tcsh` and `unzip` (needed by FreeSurfer) and the `en_US.UTF-8` locale. If you answer no, nothing runs with `sudo` and the final summary lists the commands to run yourself.
- **Launcher**: creates the `swane` launcher in `~/.local/bin` and, if that folder is not in your `PATH`, adds it in one startup file of your shell (`~/.zshrc`, `~/.bashrc` on Linux, `~/.bash_profile` on macOS), inside a block delimited by `# >>> SWANe installer >>>`. A previous `~/.local/bin/swane` not created by the installer (e.g.: from an old `pip install --user swane`) is renamed to `~/.local/bin/swane.bk`.

> [!TIP]
You don't need to activate `swane-env`: the `swane` launcher does it by itself. If you activate it by hand (`conda activate swane-env`), run `conda deactivate` before activating another environment in the same terminal.

### Installer options

Options can be passed after `bash -s --`, for example:

```
curl -fsSL https://raw.githubusercontent.com/LICE-dev/swane/main/installer/install_swane.sh | bash -s -- --yes --no-fsl
```

| **Option** | **Effect** |
| --- | --- |
| `--yes` | Answer yes to every prompt except the FSL license (including the Linux `sudo` question): the proposed conda and environments folder are used. |
| `--conda-root DIR` | Use the conda installed in `DIR`, without asking. |
| `--accept-fsl-license` | Accept the FSL license without prompting. |
| `--no-fsl` | Do not install or configure FSL (an FSL already configured in `swane-env` is kept). |
| `--swane-spec SPEC` | What to install as **SWANe**, passed to `pip install -U` (default: the latest release on PyPI). Accepted forms: a PyPI version (`swane==0.3`), a local folder, a git URL, a wheel file. **SWANe** 0.2.5 or newer is required. |
| `--miniforge-prefix DIR` | Install Miniforge in `DIR` (reused if already there) and use it, without asking; not together with `--conda-root`. Without it, choosing a new Miniforge at the prompt proposes `~/miniforge3`. |
| `--install-dir DIR` | Folder for the conda environments created by the installer: `DIR/swane-env` and, when FSL is installed, `DIR/swane-fsl` (default: the environments folder of conda). With this option only `DIR` is searched: environments already in the default location of conda are left alone. A rerun without the option keeps the folder of the previous run (the one the `swane` launcher points to); a different `DIR` creates new environments there and leaves the old ones untouched. |
| `-h`, `--help` | Show the help and exit. |

### Uninstall

To remove everything the installer created, use the conda shown on the `SWANe installer: conda` line of the installer summary (below, the default Miniforge one):

```
~/miniforge3/bin/conda env remove -n swane-env
~/miniforge3/bin/conda env remove -n swane-fsl
rm ~/.local/bin/swane
rm -f ~/.local/share/applications/swane.desktop ~/.local/share/swane/swane-launcher.sh
```

If you used `--install-dir DIR`, remove the environments by path instead: `conda env remove -p DIR/swane-env` and `conda env remove -p DIR/swane-fsl`.

Then delete the block from `# >>> SWANe installer >>>` to `# <<< SWANe installer <<<` in your shell startup file and, if you no longer need it, the Miniforge folder (`~/miniforge3`).

## Manual installation

If you prefer not to use the installer, install the [mandatory dependencies](#mandatory-dependencies) and **SWANe** by hand. Below the recommended installation order:

- Python
- Pip
- FSL (recommended)
- FreeSurfer
- Matlab Runtime for FreeSurfer
- 3D Slicer
- Graphviz
- SWANe

Then, on a terminal, launch the following command:

```
pip3 install swane
```

> [!IMPORTANT]
Starting from Ubuntu 23.04 **apt** is the default package manager for python libraries.<br/>
**SWANe** is published only on **PyPi**, therefore it's necessary to allow the **pip** installation command with the argument **––break-system-packages**:<br/>
`pip3 install swane --break-system-packages`

### SWANe on macOS with Intel CPU

On macOS with Intel CPU, PyPI does not provide TensorFlow for this architecture and pip would try to compile it from source (which takes hours). For a manual installation, create a [Conda](https://conda-forge.org/download/) environment and install TensorFlow from conda-forge before **SWANe** (the installer does it automatically):

```
conda create -n swane_env python=3.12
conda activate swane_env
conda install -c conda-forge "tensorflow>=2.18"
pip install swane
```

## Windows installation

> [!WARNING]
Windows support is **experimental**: FSL and FreeSurfer are not available, so the Resting State fMRI, the FreeSurfer analysis and the FSL processing engines cannot be used, and the 3D Slicer integration is best-effort. For a complete installation use the Windows Subsystem for Linux (see **[[SWANe on Windows|05-SWANe-on-Windows]]**).

The installer is not available on Windows. Install **SWANe** manually in a Python virtual environment:

- Install [Python 3.12](https://www.python.org/downloads/windows/) for Windows (the installer from python.org also installs the `py` launcher).
- Open a **PowerShell** window and create the virtual environment:

```
py -3.12 -m venv $HOME\swane_env
```

- Activate it and install **SWANe**:

```
& $HOME\swane_env\Scripts\Activate.ps1
python -m pip install swane
```

> [!NOTE]
If PowerShell refuses to run the activation script, allow local scripts for your user with `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, or use the Command Prompt and run `%USERPROFILE%\swane_env\Scripts\activate.bat` instead.

- OPTIONAL: install [Graphviz](https://graphviz.org/download/#windows) and [3D Slicer](https://download.slicer.org/) for Windows.

> [!IMPORTANT]
The main working directory path and the subject names cannot contain blank spaces: choose, for example, `C:\SWANe` and not a folder under `C:\Users\Your Name\...` if your user name contains a blank space.

***

# SWANe Executing

### Ubuntu/macOS

Open a new terminal window and launch the following command:

```
swane
```

The `swane` launcher created by the installer activates the `swane-env` environment by itself.

> [!NOTE]
If you installed **SWANe** manually, launch it with `python3 -m swane` instead (activating its environment first, if any).

### Windows

Open a PowerShell window, activate the **SWANe** virtual environment and launch it:

```
& $HOME\swane_env\Scripts\Activate.ps1
swane
```

> [!NOTE]
At the first launch **SWANe** asks to accept the licenses of the detected external tools (see **[[Third-party licenses|01-The-User-Interface#third-party-licenses]]**).

***

# SWANe Updating

When a new version is available, **SWANe** shows a message in the main window.

### Ubuntu/macOS

Launch again the same installer command used for the installation: it updates the existing installation.

```
curl -fsSL https://raw.githubusercontent.com/LICE-dev/swane/main/installer/install_swane.sh | bash
```

Alternatively, you can update only **SWANe** in the `swane-env` environment, using the conda shown in the installer summary (below, the default Miniforge one):

```
source ~/miniforge3/bin/activate swane-env
pip install --upgrade swane
conda deactivate
```

> [!NOTE]
If you installed **SWANe** manually, update it with `pip3 install --upgrade swane` (activating its environment first, if any).

### Windows

With the **SWANe** virtual environment activated:

```
python -m pip install --upgrade swane
```

> [!NOTE]
After an update, **SWANe** may reset the application preferences to the new defaults.

***

# Troubleshots

> [!NOTE]
On Ubuntu the installer already installs the system packages and the locale described in the following troubleshots (if you allow the `sudo` step). They are mostly useful for manual installations.

## Ubuntu Freesurfer and tcsh

After the installation of FreeSurfer, the following error may occur at SWANe launching:

$ /usr/local/freesurfer/bin/recon-all: /bin/tcsh: badinterpreter: No such file or directory

To solve it, launch the following installation command.

```
sudo apt install tcsh
```

## Install thir party libraries in Mac OS

To use all **SWANE** funcitionalities you need to install lot of different tools and some of them are marked as unsecure or third party.
In order to allow them to be installed you should follow this steps:

* Open System Settings.

* Click Privacy & Security, scroll down, and click the Open Anyway button to confirm your intent to open or install the app.

![macos-sequoia-system-settings-privacy-and-security-open-app-anyway](https://github.com/LICE-dev/swane/raw/main/assets/wiki/macos-sequoia-open-anyway.png)


* The warning prompt apper and, if you're absolutely sure that you want to open the app anyway, you can click Open.

* The app is now saved as an exception to your security settings, and you can open it in the future by double-clicking it, just as you can any authorized app.

For more information about privacy and security for macos please look at https://support.apple.com/en-us/102445

## SWANe and the FSL Python

FSL and FreeSurfer install their own Python interpreters. **SWANe** must be executed with its own Python 3.12 environment (the `swane-env` created by the installer), never with the FSL (**fslpython**) or FreeSurfer (**fspython**) ones. The installer takes care of this: the `swane` launcher always uses `swane-env`, and only the FSL command wrappers are added to its `PATH`.

If **SWANe** detects that it was started with the FSL Python, because of a conflict between the FSL and FreeSurfer configurations in your shell profile, it shows an alert window and can fix the configuration file automatically (see **[[FreeSurfer/FSL conflict with Python|04-Dependencies-Guides#freesurferfsl-conflict-with-python]]**).

## Missing liblxml2

**libxml2** is a C library and a direct and mandatory dependency for a wide range of other libraries.

If the installation of SWANe fails because this library is not present in your OS, you can easily solve the issue by installing the [**lxml toolkit**](https://lxml.de/installation.html).

### Ubuntu

On a terminal window launch the following command:

```
sudo apt install python3-lxml
```

## Missing OpenGL packages

**OpenGL** is a multiplatform utility for 2D and 3D graphic renderig.

The missing of some or all OpenGL packages will bring to an error like this:

```
qt.qpa.plugin could not load the Qt platform plugin "xcb" in "" even though it was found
```

### Ubuntu

On a terminal window launch the following command:

```
sudo apt-get install '^libxcb.*-dev' libx11-xcb-dev libglu1-mesa-dev libxrender-dev libxi-dev libxkbcommon-dev libxkbcommon-x11-dev libegl1
```

if the problem persists after the OpenGL packages installation, and the launch of SWANe returns an error like this:

```
qt.qpa.plugin: Could not load the Qt platform plugin "wayland" in "" even though it was found.
```

it's necessary to update the **.profile** configuration, adding the following string (not needed if you launch **SWANe** with the `swane` launcher created by the installer, which already sets it):

```
export QT_QPA_PLATFORM=xcb
```

## Missing libxcb-cursor0

**libxcb-cursor0** is a porting for Xlib functions. a C library and a direct and mandatory dependency for a wide range of other libraries.

Some of the Ubuntu versions may need the manual installation of this package.

### Ubuntu

On a terminal window launch the following command:

```
sudo apt install libxcb-cursor0
```

## Missing locale

Some of the new Ubuntu installation may miss the locale setup, that brings to an error with FSL, as follows:

```
LC_ALL: cannot change locale (en_US.UTF-8)
```

**SWANe** Home tab reports this issue with the message *FSL detected, but locale en_US.utf8 not available*.

To fix the issue generate and set the locale for your OS.

### Ubuntu

On a terminal window launch the following command:

```
sudo locale-gen en_US.UTF-8
```

## Missing dc and bc

Some FSL scripts need the **dc** and **bc** calculators, which may be missing in minimal Ubuntu installations.

### Ubuntu

On a terminal window launch the following command:

```
sudo apt install dc bc
```

## unzip: command not found 

Some of the new Ubuntu installation may miss the unzip utility, that brings to an error with the MATLAB Runtime installation through FreeSurfer.

```
./fs_install_mcr: line 62: unzip: command not found
```

To fix the issue just install the unzip utility

### Ubuntu

On a terminal window launch the following command:

```
sudo apt install unzip -y
```
