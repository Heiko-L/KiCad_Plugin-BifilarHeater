# -*- coding: utf-8 -*-

###########################################################################
## Python code generated with wxFormBuilder (version 4.2.1-0-g80c4cb6-dirty)
## http://www.wxformbuilder.org/
##
## PLEASE DO *NOT* EDIT THIS FILE!
###########################################################################

import wx
import wx.xrc

import gettext
_ = gettext.gettext

###########################################################################
## Class BifilarHeaterDlgFB
###########################################################################

class BifilarHeaterDlgFB ( wx.Dialog ):

    def __init__( self, parent ):
        wx.Dialog.__init__ ( self, parent, id = wx.ID_ANY, title = wx.EmptyString, pos = wx.DefaultPosition, size = wx.Size( 602,431 ), style = wx.DEFAULT_DIALOG_STYLE )

        self.SetSizeHints( wx.DefaultSize, wx.DefaultSize )

        bSizer1 = wx.BoxSizer( wx.VERTICAL )

        fgSizer2 = wx.FlexGridSizer( 0, 3, 0, 0 )
        fgSizer2.AddGrowableCol( 1 )
        fgSizer2.SetFlexibleDirection( wx.BOTH )
        fgSizer2.SetNonFlexibleGrowMode( wx.FLEX_GROWMODE_SPECIFIED )

        self.m_staticText4 = wx.StaticText( self, wx.ID_ANY, _(u"heating area height"), wx.DefaultPosition, wx.DefaultSize, 0 )
        self.m_staticText4.Wrap( -1 )

        fgSizer2.Add( self.m_staticText4, 0, wx.ALIGN_CENTER_VERTICAL|wx.ALL, 5 )

        self.m_heatingHeightValue = wx.TextCtrl( self, wx.ID_ANY, _(u"50"), wx.DefaultPosition, wx.DefaultSize, 0 )
        fgSizer2.Add( self.m_heatingHeightValue, 1, wx.ALL|wx.EXPAND, 5 )

        m_heatingHeightUnitChoices = [ _(u"mm") ]
        self.m_heatingHeightUnit = wx.Choice( self, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, m_heatingHeightUnitChoices, 0 )
        self.m_heatingHeightUnit.SetSelection( 0 )
        fgSizer2.Add( self.m_heatingHeightUnit, 0, wx.ALIGN_CENTER_VERTICAL|wx.ALL, 5 )

        self.m_staticText3 = wx.StaticText( self, wx.ID_ANY, _(u"heating area width"), wx.DefaultPosition, wx.DefaultSize, 0 )
        self.m_staticText3.Wrap( -1 )

        fgSizer2.Add( self.m_staticText3, 0, wx.ALIGN_CENTER_VERTICAL|wx.ALL|wx.LEFT, 5 )

        self.m_heatingWidthValue = wx.TextCtrl( self, wx.ID_ANY, _(u"50"), wx.DefaultPosition, wx.DefaultSize, 0 )
        fgSizer2.Add( self.m_heatingWidthValue, 1, wx.ALL|wx.EXPAND, 5 )

        m_heatingWidthUnitChoices = [ _(u"mm") ]
        self.m_heatingWidthUnit = wx.Choice( self, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, m_heatingWidthUnitChoices, 0 )
        self.m_heatingWidthUnit.SetSelection( 0 )
        fgSizer2.Add( self.m_heatingWidthUnit, 0, wx.ALIGN_CENTER_VERTICAL|wx.ALL, 5 )

        self.m_staticText2 = wx.StaticText( self, wx.ID_ANY, _(u"isolation width"), wx.DefaultPosition, wx.DefaultSize, 0 )
        self.m_staticText2.Wrap( -1 )

        fgSizer2.Add( self.m_staticText2, 0, wx.ALIGN_CENTER_VERTICAL|wx.ALIGN_LEFT|wx.ALL, 5 )

        self.m_isolationWidthValue = wx.TextCtrl( self, wx.ID_ANY, _(u"0,2"), wx.DefaultPosition, wx.DefaultSize, 0 )
        fgSizer2.Add( self.m_isolationWidthValue, 1, wx.ALL|wx.EXPAND, 5 )

        m_isolationWidthUnitChoices = [ _(u"mm") ]
        self.m_isolationWidthUnit = wx.Choice( self, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, m_isolationWidthUnitChoices, 0 )
        self.m_isolationWidthUnit.SetSelection( 0 )
        fgSizer2.Add( self.m_isolationWidthUnit, 0, wx.ALIGN_CENTER_VERTICAL|wx.ALL, 5 )

        self.m_staticText1 = wx.StaticText( self, wx.ID_ANY, _(u"track width"), wx.DefaultPosition, wx.DefaultSize, 0 )
        self.m_staticText1.Wrap( -1 )

        fgSizer2.Add( self.m_staticText1, 0, wx.ALIGN_CENTER_VERTICAL|wx.ALL, 5 )

        self.m_trackWidthValue = wx.TextCtrl( self, wx.ID_ANY, _(u"0,2"), wx.DefaultPosition, wx.DefaultSize, 0 )
        self.m_trackWidthValue.SetMaxLength( 5 )
        fgSizer2.Add( self.m_trackWidthValue, 1, wx.ALL|wx.EXPAND, 5 )

        m_trackWidthUnitChoices = [ _(u"mm") ]
        self.m_trackWidthUnit = wx.Choice( self, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, m_trackWidthUnitChoices, 0 )
        self.m_trackWidthUnit.SetSelection( 0 )
        fgSizer2.Add( self.m_trackWidthUnit, 0, wx.ALIGN_CENTER_VERTICAL|wx.ALL, 5 )

        self.m_staticText5 = wx.StaticText( self, wx.ID_ANY, _(u"track thickness"), wx.DefaultPosition, wx.DefaultSize, 0 )
        self.m_staticText5.Wrap( -1 )

        fgSizer2.Add( self.m_staticText5, 0, wx.ALIGN_CENTER_VERTICAL|wx.ALL, 5 )

        self.m_trackThicknessValue = wx.TextCtrl( self, wx.ID_ANY, _(u"0,035"), wx.DefaultPosition, wx.DefaultSize, 0 )
        fgSizer2.Add( self.m_trackThicknessValue, 0, wx.ALL|wx.EXPAND, 5 )

        m_trackThicknessUnitChoices = [ _(u"mm") ]
        self.m_trackThicknessUnit = wx.Choice( self, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, m_trackThicknessUnitChoices, 0 )
        self.m_trackThicknessUnit.SetSelection( 0 )
        fgSizer2.Add( self.m_trackThicknessUnit, 0, wx.ALL, 5 )

        self.m_staticText6 = wx.StaticText( self, wx.ID_ANY, _(u"Electrical resistivity"), wx.DefaultPosition, wx.DefaultSize, 0 )
        self.m_staticText6.Wrap( -1 )

        fgSizer2.Add( self.m_staticText6, 0, wx.ALIGN_CENTER_VERTICAL|wx.ALL, 5 )

        m_electricalResistivityValueChoices = [ _(u"0,01721") ]
        self.m_electricalResistivityValue = wx.ComboBox( self, wx.ID_ANY, _(u"0,01721"), wx.DefaultPosition, wx.DefaultSize, m_electricalResistivityValueChoices, 0 )
        self.m_electricalResistivityValue.SetSelection( 0 )
        fgSizer2.Add( self.m_electricalResistivityValue, 0, wx.ALL|wx.EXPAND, 5 )

        self.m_staticText7 = wx.StaticText( self, wx.ID_ANY, _(u" Ω*mm²/m"), wx.DefaultPosition, wx.DefaultSize, 0 )
        self.m_staticText7.Wrap( -1 )

        fgSizer2.Add( self.m_staticText7, 0, wx.ALIGN_CENTER_VERTICAL|wx.ALL, 5 )


        bSizer1.Add( fgSizer2, 0, wx.EXPAND, 5 )

        self.m_buttonCalc = wx.Button( self, wx.ID_ANY, _(u"Calculate"), wx.DefaultPosition, wx.DefaultSize, 0 )
        bSizer1.Add( self.m_buttonCalc, 0, wx.ALIGN_CENTER_HORIZONTAL|wx.ALIGN_CENTER_VERTICAL|wx.ALIGN_TOP|wx.ALL, 5 )

        fgSizer3 = wx.FlexGridSizer( 0, 4, 0, 0 )
        fgSizer3.AddGrowableCol( 1 )
        fgSizer3.AddGrowableCol( 3 )
        fgSizer3.SetFlexibleDirection( wx.BOTH )
        fgSizer3.SetNonFlexibleGrowMode( wx.FLEX_GROWMODE_SPECIFIED )

        self.m_staticText8 = wx.StaticText( self, wx.ID_ANY, _(u"conductor length"), wx.DefaultPosition, wx.DefaultSize, 0 )
        self.m_staticText8.Wrap( -1 )

        fgSizer3.Add( self.m_staticText8, 0, wx.ALIGN_CENTER_VERTICAL|wx.ALL, 5 )

        self.m_outputLength = wx.TextCtrl( self, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.DefaultSize, wx.TE_READONLY )
        self.m_outputLength.Enable( False )

        fgSizer3.Add( self.m_outputLength, 0, wx.ALL|wx.EXPAND, 5 )

        self.m_staticText9 = wx.StaticText( self, wx.ID_ANY, _(u"heater resistance"), wx.DefaultPosition, wx.DefaultSize, 0 )
        self.m_staticText9.Wrap( -1 )

        fgSizer3.Add( self.m_staticText9, 0, wx.ALIGN_CENTER_VERTICAL|wx.ALL, 5 )

        self.m_outputResistance = wx.TextCtrl( self, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.DefaultSize, wx.TE_READONLY )
        self.m_outputResistance.Enable( False )

        fgSizer3.Add( self.m_outputResistance, 0, wx.ALL|wx.EXPAND, 5 )


        bSizer1.Add( fgSizer3, 1, wx.EXPAND, 5 )

        m_sdbSizer1 = wx.StdDialogButtonSizer()
        self.m_sdbSizer1OK = wx.Button( self, wx.ID_OK )
        m_sdbSizer1.AddButton( self.m_sdbSizer1OK )
        self.m_sdbSizer1Cancel = wx.Button( self, wx.ID_CANCEL )
        m_sdbSizer1.AddButton( self.m_sdbSizer1Cancel )
        m_sdbSizer1.Realize()

        bSizer1.Add( m_sdbSizer1, 1, wx.EXPAND, 5 )


        self.SetSizer( bSizer1 )
        self.Layout()

        self.Centre( wx.BOTH )

        # Connect Events
        self.m_buttonCalc.Bind( wx.EVT_BUTTON, self.OnCalcButtonClick )

    def __del__( self ):
        pass


    # Virtual event handlers, override them in your derived class
    def OnCalcButtonClick( self, event ):
        event.Skip()


