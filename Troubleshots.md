## FreeSurfer/FSL conflict with Python

A [known issue](https://github.com/freesurfer/freesurfer/pull/1072) with FSL \>= 6.0.6 can cause the error shown in the following screenshot.

To fix it, you can follow the instruction displayed in the alert window.

We recommend you to use the automatic error fixing option.

![](RackMultipart20231204-1-abwxnz_html_93c453d84c7f8976.png)

**Fig. 16 - FSL \>= 6.0.6 issue**

## Scipy error with Apple Silicon mac

During SWANe installation with pip, the following error may occur on hardwares with Apple Silicon CPU:

$ pip3 install swane

[…]

error: metadata-generation-failed

 ![Shape174](RackMultipart20231204-1-abwxnz_html_34e94547007a2a19.gif)

To fix it, you can install Scipy manually with Homebrew before SWANe, using the following command:

$ brew install scipy

 ![Shape175](RackMultipart20231204-1-abwxnz_html_335397d822bd409a.gif)

## Ubuntu Freesurfer and tcsh

After the installation of FreeSurfer, the following error may occour at SWANe launching:

$ /usr/local/freesurfer/bin/recon-all: /bin/tcsh: badinterpreter: No such file or directory

 ![Shape176](RackMultipart20231204-1-abwxnz_html_335397d822bd409a.gif)

To solve it, launch the following install command.

$ sudo apt install tcsh

 ![Shape177](RackMultipart20231204-1-abwxnz_html_335397d822bd409a.gif)

##

## SWANe and Anaconda

Anaconda is a distribution of the Python and R programming languages for scientific computing.

Anaconda uses its own environment and its own python interpreter for the execution of packages and softwares, and it is often set as the default environment in the terminal window of the OS after its installation.

Currently there is no SWANe version compatible with the Anaconda environment, due a known issue with FSL and some of its functions (e.g.: the BET function).

We're working on it, but in the meantime, to make sure SWANe can work properly, you can launch the SWANe installation command outside the Anaconda environment and without using its python interpreter.

To point the right python interpreter, you can specify its full path in the installation and launch command of SWANe.

After the installation you can also create a customized alias to make it easier to start SWANe.

## Missing liblxml2

**libxml2** is a C library and a direct and mandatory dependency for a wide range of other libraries.

If the installation of SWANe fails because this library is not present in your OS, you can easily solve the issue by installing the [**lxml toolkit**](https://lxml.de/installation.html).

**Ubuntu**

On a terminal window launch the following command:

$ sudo apt-get install python3-lxml

 ![Shape178](RackMultipart20231204-1-abwxnz_html_972592bc25f468f6.gif)

**macOS**

On a terminal window launch the following command:

$ sudo port install py27-lxml

 ![Shape179](RackMultipart20231204-1-abwxnz_html_972592bc25f468f6.gif)

If you haven't already done it, your OS will ask you to install **Xcode**.