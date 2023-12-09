## SWANe main config file

All SWANe application preferences are stored in a .SWANe hidden text file contained in the $HOME directory.

If a conflict occurs during the SWANe execution, the User can refresh the application to the default status by deleting this file. SWANe will create a new .SWANe text file with the default preferences at the next start.

Moreover, you can manually change each preference (at your own risk).

## The patient folder tree

At the creation of a new patient, SWANe will set up its folder tree inside the software main directory.

The patient folder tree contains the results of the analyses launched on the patient DICOM files and a wide variety of information that can be useful for whom wants to better understand the SWANe functionalities.

![](RackMultipart20231204-1-abwxnz_html_ff55cfeaaaa5ca.png)

**Fig. 19 - The patient folder tree**

Each patient folder contains a hidden .config text file. This file stores all the analyses options set via the Workflow Preferences window.

Deleting this file will reset all the patient options to default.

## The DICOM folder

The **DICOM folder** is the storage of the DICOM files added to the patient in the **Data Load subtab**.

This folder contains a subfolder for each type of analysis that can be done with SWANe.

![](RackMultipart20231204-1-abwxnz_html_8d548d7012ec39c5.png)

**Fig. 20 - The DICOM folder**

## The Graph folder

The **Graph folder** contains the images of the analysis algorithms launched on the patient.

![](RackMultipart20231204-1-abwxnz_html_bf725f58927daa73.png)

**Fig. 21 - The Graph folder**

## The Log folder

The **Log folder** contains log of the analysis done on the patient.

ⓘInfo

It is good practice to attach this log file to any bug reports to allow SWANe develoeprs to understand the issue you are encountering.

 ![Shape189](RackMultipart20231204-1-abwxnz_html_676ed2ed019dc318.gif)

![](RackMultipart20231204-1-abwxnz_html_d31126693ec66400.png)

**Fig. 22 - The Log folder**

## The Nipype folder

The **Nipype folder** is the storage of the commands and the algorithm operations of each analysis.

![](RackMultipart20231204-1-abwxnz_html_41c514c20638977f.png)

**Fig. 23 - The Nipype folder**

ⓘInfo

For those who want to have details of the operations of SWANe and the external libraries used (FSL, FreeSurfer, etc.), it is possible to read the full command launched by SWANe reading the file command.txt

 ![Shape190](RackMultipart20231204-1-abwxnz_html_b4e2ecaec3f382ee.gif)

**$command.txt**

bet ref.nii.gz ref\_brain.nii.gz –f 0.50 –m –R -t

 ![Shape191](RackMultipart20231204-1-abwxnz_html_e537cb3fbceaf386.gif)

## The Scene folder

The **Scene folder** is the storage of the outputs of all the completed SWANe analyses for the patient.

![](RackMultipart20231204-1-abwxnz_html_57c593cbbddaec47.png)

**Fig. 24 - The Scene folder**