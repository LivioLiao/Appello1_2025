from database.DB_connect import DBConnect
from model.artist import Artist
from model.album import Album
from model.connection import Connection

class DAO:

    @staticmethod
    def get_all_artists():

        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT *
                FROM artist a
                """
        cursor.execute(query)
        for row in cursor:
            artist = Artist(id=row['id'], name=row['name'])
            result.append(artist)
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_artists_with_min_albums(min_albums, artist_dictionary):
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
                SELECT al.artist_id
                FROM artist al
                GROUP BY al.artist_id
                HAVING COUNT (*) >= %s
                """

        cursor.execute(query, (min_albums, ))
        for row in cursor:
            artist = artist_dictionary[row['artist_id']]
            result.append(artist)
        cursor.close()
        conn.close()
        return result

