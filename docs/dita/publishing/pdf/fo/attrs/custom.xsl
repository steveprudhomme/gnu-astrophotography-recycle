<?xml version="1.0" encoding="UTF-8"?>
<!-- SPDX-License-Identifier: GPL-3.0-or-later; Copyright (C) 2026 Steve Prud'Homme -->
<!-- FR : Réglages originaux du manuel ; formats en mm, tailles en points. -->
<!-- EN: Original manual settings; dimensions in mm, type sizes in points. -->
<!-- FR : Les familles Noto sont préparées explicitement dans la configuration FOP locale. -->
<!-- EN: Noto families are explicitly prepared in the local FOP configuration. -->
<xsl:stylesheet xmlns:xsl="http://www.w3.org/1999/XSL/Transform" version="3.0">
  <xsl:variable name="page-width">215.9mm</xsl:variable>
  <xsl:variable name="page-height">279.4mm</xsl:variable>
  <xsl:variable name="page-margins">22mm</xsl:variable>
  <xsl:variable name="side-col-width">0pt</xsl:variable>
  <xsl:variable name="default-font-size">11pt</xsl:variable>
  <xsl:variable name="default-line-height">15pt</xsl:variable>
  <xsl:variable name="generate-front-cover" select="true()"/>
  <xsl:variable name="generate-toc" select="true()"/>
  <xsl:attribute-set name="__fo__root">
    <xsl:attribute name="font-family">Noto Sans</xsl:attribute>
    <xsl:attribute name="color">#172b3a</xsl:attribute>
  </xsl:attribute-set>
  <xsl:attribute-set name="common.title">
    <xsl:attribute name="font-family">Noto Sans</xsl:attribute>
    <xsl:attribute name="color">#102d44</xsl:attribute>
  </xsl:attribute-set>
  <xsl:attribute-set name="common.link">
    <xsl:attribute name="color">#064d8c</xsl:attribute>
    <xsl:attribute name="text-decoration">underline</xsl:attribute>
  </xsl:attribute-set>
  <xsl:attribute-set name="codeph">
    <xsl:attribute name="font-family">Noto Sans Mono</xsl:attribute>
  </xsl:attribute-set>
  <xsl:attribute-set name="codeblock">
    <xsl:attribute name="font-family">Noto Sans Mono</xsl:attribute>
    <xsl:attribute name="font-size">9.5pt</xsl:attribute>
    <xsl:attribute name="line-height">13pt</xsl:attribute>
    <xsl:attribute name="background-color">#f4f7f9</xsl:attribute>
    <xsl:attribute name="wrap-option">wrap</xsl:attribute>
    <xsl:attribute name="hyphenate">false</xsl:attribute>
  </xsl:attribute-set>
  <!-- FR : Dimensionner le schéma complet dans la largeur utile, sans découpage. -->
  <!-- EN: Fit the complete diagram inside the usable width, without cropping. -->
  <xsl:attribute-set name="image">
    <xsl:attribute name="width">160mm</xsl:attribute>
    <xsl:attribute name="height">auto</xsl:attribute>
    <xsl:attribute name="content-width">scale-to-fit</xsl:attribute>
    <xsl:attribute name="content-height">auto</xsl:attribute>
    <xsl:attribute name="scaling">uniform</xsl:attribute>
  </xsl:attribute-set>
</xsl:stylesheet>
